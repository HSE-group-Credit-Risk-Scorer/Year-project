from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


Flag = Literal[0, 1]
Count = Annotated[int, Field(ge=0)]
Amount = Annotated[float, Field(ge=0)]


class Loan(BaseModel):
    """Одна строка X из чекпойнта 3 до применения ColumnTransformer."""

    model_config = ConfigDict(extra="forbid", allow_inf_nan=False, str_min_length=1)

    loan_amnt: float = Field(gt=0, description="Запрошенная сумма в долларах США")
    funded_amnt: Amount
    funded_amnt_inv: Amount
    term: Literal[36, 60]
    int_rate: Amount
    installment: Amount
    grade: str
    sub_grade: str
    emp_length: Count | None
    home_ownership: str
    annual_inc: Amount
    verification_status: str
    purpose: str
    zip_code: str
    addr_state: str
    dti: float
    delinq_2yrs: Count
    fico_range_low: Count
    fico_range_high: Count
    inq_last_6mths: Count
    has_delinq: Flag
    has_public_record: Flag
    open_acc: Count
    pub_rec: Count
    revol_bal: Amount
    revol_util: Amount
    total_acc: Count
    initial_list_status: str
    application_type: str
    acc_now_delinq: Count
    tot_coll_amt: Amount | None
    tot_cur_bal: Amount | None
    total_rev_hi_lim: Amount | None
    acc_open_past_24mths: Count | None
    avg_cur_bal: Amount | None
    bc_open_to_buy: float | None
    bc_util: Amount | None
    chargeoff_within_12_mths: Count
    delinq_amnt: Amount
    mo_sin_old_il_acct: Count | None
    mo_sin_old_rev_tl_op: Count | None
    mo_sin_rcnt_rev_tl_op: Count | None
    mo_sin_rcnt_tl: Count | None
    mort_acc: Count | None
    mths_since_recent_bc: Count | None
    has_bc_delinq: Flag
    has_recent_inq: Flag
    has_revol_delinq: Flag
    num_accts_ever_120_pd: Count | None
    num_actv_bc_tl: Count | None
    num_actv_rev_tl: Count | None
    num_bc_sats: Count | None
    num_bc_tl: Count | None
    num_il_tl: Count | None
    num_op_rev_tl: Count | None
    num_rev_accts: Count | None
    num_rev_tl_bal_gt_0: Count | None
    num_sats: Count | None
    num_tl_120dpd_2m: Count | None
    num_tl_30dpd: Count | None
    num_tl_90g_dpd_24m: Count | None
    num_tl_op_past_12m: Count | None
    pct_tl_nvr_dlq: Amount | None
    percent_bc_gt_75: Amount | None
    pub_rec_bankruptcies: Count
    tax_liens: Count
    tot_hi_cred_lim: Amount | None
    total_bal_ex_mort: Amount | None
    total_bc_limit: Amount | None
    total_il_high_credit_limit: Amount | None
    disbursement_method: str
    credit_history_months: Count

    @model_validator(mode="after")
    def check_fico_range(self):
        if self.fico_range_low > self.fico_range_high:
            raise ValueError("Нижняя граница FICO не может быть выше верхней")
        return self
