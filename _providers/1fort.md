---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 228
  human_in_the_loop: 2
  name: 1Fort Agentic Access
  operation_count: 574
  slug: 1fort-agentic-access
  summary_line: 574 operations · 228 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort agent_runtime (v2) API
  slug: 1fort-agent-runtime-v2-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Analytics API
  slug: 1fort-analytics-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort application: applications API'
  slug: 1fort-application-applications-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort application: clients API'
  slug: 1fort-application-clients-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort application (v2): applications API'
  slug: 1fort-application-v2-applications-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort application (v2): coverages API'
  slug: 1fort-application-v2-coverages-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Deprecated.** Legacy Ascend billing/payments; use the Billing (v2) endpoints instead. **Access:** mixed; some endpoints are public, others require JWT or an API key (per endpoint).'
  name: 1Fort Ascend API
  slug: 1fort-ascend-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Deprecated.** Legacy Ascend billing/payments; use the Billing (v2) endpoints instead. **Access:** requires a JWT access token.'
  name: 1Fort ascend (v2) API
  slug: 1fort-ascend-v2-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: Sign in / sign up via Google or Office365 OAuth and refresh JWT access tokens. **Access:** mixed; some endpoints are public, others require JWT (per endpoint).
  name: 1Fort Auth API
  slug: 1fort-auth-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: One-time-password (OTP) authentication. **Access:** public; no authentication required.
  name: 1Fort Authentication API
  slug: 1fort-authentication-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: Billing and payments. Replaces the deprecated Ascend payment endpoints. **Access:** requires a JWT access token.
  name: 1Fort billing (v2) API
  slug: 1fort-billing-v2-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort broker: ai-customization-types API'
  slug: 1fort-broker-ai-customization-types-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort broker: ai-customizations API'
  slug: 1fort-broker-ai-customizations-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Broker Ams Integration API
  slug: 1fort-broker-ams-integration-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** mixed; some endpoints are public, others require JWT (per endpoint).'
  name: 1Fort Broker API
  slug: 1fort-broker-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort broker: clients API'
  slug: 1fort-broker-clients-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort broker: email_preferences API'
  slug: 1fort-broker-email-preferences-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** public; no authentication required.'
  name: 1Fort Broker Google API
  slug: 1fort-broker-google-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Broker Groups API
  slug: 1fort-broker-groups-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** public; no authentication required.'
  name: 1Fort Broker Office365 API
  slug: 1fort-broker-office365-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** public; no authentication required.'
  name: 1Fort Broker Office365 Individual API
  slug: 1fort-broker-office365-individual-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort broker: proposal-preferences API'
  slug: 1fort-broker-proposal-preferences-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Broker Settings API
  slug: 1fort-broker-settings-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort broker: take-rates API'
  slug: 1fort-broker-take-rates-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort broker: user-ai-customizations API'
  slug: 1fort-broker-user-ai-customizations-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort broker: users API'
  slug: 1fort-broker-users-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort broker (v2): applications API'
  slug: 1fort-broker-v2-applications-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort broker (v2): clients API'
  slug: 1fort-broker-v2-clients-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort broker (v2): coverages API'
  slug: 1fort-broker-v2-coverages-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort broker (v2): email-templates API'
  slug: 1fort-broker-v2-email-templates-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort broker (v2): quote-policies API'
  slug: 1fort-broker-v2-quote-policies-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort broker (v2): quotes API'
  slug: 1fort-broker-v2-quotes-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort broker (v2): storefront API'
  slug: 1fort-broker-v2-storefront-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort broker (v2): team-users API'
  slug: 1fort-broker-v2-team-users-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Business Admin API
  slug: 1fort-business-admin-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Business API
  slug: 1fort-business-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Business Broker Users API
  slug: 1fort-business-broker-users-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Business User API
  slug: 1fort-business-user-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Carrier API
  slug: 1fort-carrier-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: Checkout and payment session endpoints. **Access:** public; no authentication required.
  name: 1Fort Checkout API
  slug: 1fort-checkout-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Email AI Agent API
  slug: 1fort-email-ai-agent-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Email AI Agent - Attachments API
  slug: 1fort-email-ai-agent-attachments-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Email AI Agent - Businesses API
  slug: 1fort-email-ai-agent-businesses-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Email AI Agent - Entities API
  slug: 1fort-email-ai-agent-entities-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Email AI Agent - Markets API
  slug: 1fort-email-ai-agent-markets-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Email AI Agent - Profiles API
  slug: 1fort-email-ai-agent-profiles-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Email AI Agent - Reference Data API
  slug: 1fort-email-ai-agent-reference-data-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Email AI API
  slug: 1fort-email-ai-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort email_ai (v2): attachments API'
  slug: 1fort-email-ai-v2-attachments-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort email_ai (v2): carriers API'
  slug: 1fort-email-ai-v2-carriers-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort email_ai (v2): coverage-types API'
  slug: 1fort-email-ai-v2-coverage-types-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort email_ai (v2): emails API'
  slug: 1fort-email-ai-v2-emails-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** public; no authentication required.'
  name: '1Fort email_ai (v2): gmail API'
  slug: 1fort-email-ai-v2-gmail-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** public; no authentication required.'
  name: '1Fort email_ai (v2): office365 API'
  slug: 1fort-email-ai-v2-office365-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort email_ai (v2): profiles API'
  slug: 1fort-email-ai-v2-profiles-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort email_ai (v2): wholesalers API'
  slug: 1fort-email-ai-v2-wholesalers-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort google_workspace (v2) API
  slug: 1fort-google-workspace-v2-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** mixed; some endpoints are public, others require JWT or an API key (per endpoint).'
  name: 1Fort herald (v2) API
  slug: 1fort-herald-v2-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort indications (v2) API
  slug: 1fort-indications-v2-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort insurance (v2) API
  slug: 1fort-insurance-v2-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: Invitations for broker and business users. **Access:** mixed; some endpoints are public, others require JWT (per endpoint).
  name: 1Fort Invite API
  slug: 1fort-invite-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: Legal documents and agreements. **Access:** requires a JWT access token.
  name: 1Fort Legal API
  slug: 1fort-legal-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort market (v2) API
  slug: 1fort-market-v2-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Markets API
  slug: 1fort-markets-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Markets - Business API
  slug: 1fort-markets-business-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort office365 (v2) API
  slug: 1fort-office365-v2-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort premium_finance (v2) API
  slug: 1fort-premium-finance-v2-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort quote_ai (v2) API
  slug: 1fort-quote-ai-v2-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort quote: applications API'
  slug: 1fort-quote-applications-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort quote: clients API'
  slug: 1fort-quote-clients-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort quote: quotes API'
  slug: 1fort-quote-quotes-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort quote (v2): application API'
  slug: 1fort-quote-v2-application-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort quote (v2): binders API'
  slug: 1fort-quote-v2-binders-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** public; no authentication required.'
  name: '1Fort quote (v2): checkout API'
  slug: 1fort-quote-v2-checkout-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort quote (v2): cios API'
  slug: 1fort-quote-v2-cios-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort quote (v2): coverages API'
  slug: 1fort-quote-v2-coverages-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort quote (v2): quote-policies API'
  slug: 1fort-quote-v2-quote-policies-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort quote (v2): quotes API'
  slug: 1fort-quote-v2-quotes-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort quote (v2): tasks API'
  slug: 1fort-quote-v2-tasks-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Reports API
  slug: 1fort-reports-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Reward API
  slug: 1fort-reward-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Risk Manager API
  slug: 1fort-risk-manager-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Sanity Check AI API
  slug: 1fort-sanity-check-ai-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: Insured-facing storefront endpoints. Access is scoped by storefront identity (public links, API key, or storefront permission) rather than a user JWT. **Access:** mixed; some endpoints are public, oth
  name: 1Fort storefront (v2) API
  slug: 1fort-storefront-v2-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** mixed; some endpoints are public, others require JWT (per endpoint).'
  name: 1Fort Stripe API
  slug: 1fort-stripe-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token or an API key.'
  name: 1Fort Suggestion AI API
  slug: 1fort-suggestion-ai-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort treasury (v2) API
  slug: 1fort-treasury-v2-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort User API
  slug: 1fort-user-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort user: default-access-role API'
  slug: 1fort-user-default-access-role-api
artifact_total: 193
asyncapis:
- description: ''
  name: 1Fort Webhooks
  slug: 1fort-webhooks
collections:
- collection_type: open
  name: 1Fort API Documentation agent_runtime (v2) agent_runtime (v2) API
  slug: open-1fort-agent-runtime-v2-api
- collection_type: open
  name: 1Fort API Documentation Analytics API
  slug: open-1fort-analytics-api
- collection_type: open
  name: '1Fort API Documentation application: applications API'
  slug: open-1fort-application-applications-api
- collection_type: open
  name: '1Fort API Documentation application: clients API'
  slug: open-1fort-application-clients-api
- collection_type: open
  name: '1Fort API Documentation application (v2): applications API'
  slug: open-1fort-application-v2-applications-api
- collection_type: open
  name: '1Fort API Documentation application (v2): coverages API'
  slug: open-1fort-application-v2-coverages-api
- collection_type: open
  name: 1Fort API Documentation Ascend API
  slug: open-1fort-ascend-api
- collection_type: open
  name: 1Fort API Documentation ascend (v2) ascend (v2) API
  slug: open-1fort-ascend-v2-api
- collection_type: open
  name: 1Fort API Documentation Auth API
  slug: open-1fort-auth-api
- collection_type: open
  name: 1Fort API Documentation Authentication API
  slug: open-1fort-authentication-api
- collection_type: open
  name: 1Fort API Documentation billing (v2) billing (v2) API
  slug: open-1fort-billing-v2-api
- collection_type: open
  name: '1Fort API Documentation broker: ai-customization-types API'
  slug: open-1fort-broker-ai-customization-types-api
- collection_type: open
  name: '1Fort API Documentation broker: ai-customizations API'
  slug: open-1fort-broker-ai-customizations-api
- collection_type: open
  name: 1Fort API Documentation Broker Ams Integration API
  slug: open-1fort-broker-ams-integration-api
- collection_type: open
  name: 1Fort API Documentation Broker API
  slug: open-1fort-broker-api
- collection_type: open
  name: '1Fort API Documentation broker: clients API'
  slug: open-1fort-broker-clients-api
- collection_type: open
  name: '1Fort API Documentation broker: email_preferences API'
  slug: open-1fort-broker-email-preferences-api
- collection_type: open
  name: 1Fort API Documentation Broker Google API
  slug: open-1fort-broker-google-api
- collection_type: open
  name: 1Fort API Documentation Broker Groups API
  slug: open-1fort-broker-groups-api
- collection_type: open
  name: 1Fort API Documentation Broker Office365 API
  slug: open-1fort-broker-office365-api
- collection_type: open
  name: 1Fort API Documentation Broker Office365 Individual API
  slug: open-1fort-broker-office365-individual-api
- collection_type: open
  name: '1Fort API Documentation broker: proposal-preferences API'
  slug: open-1fort-broker-proposal-preferences-api
- collection_type: open
  name: 1Fort API Documentation Broker Settings API
  slug: open-1fort-broker-settings-api
- collection_type: open
  name: '1Fort API Documentation broker: take-rates API'
  slug: open-1fort-broker-take-rates-api
- collection_type: open
  name: '1Fort API Documentation broker: user-ai-customizations API'
  slug: open-1fort-broker-user-ai-customizations-api
- collection_type: open
  name: '1Fort API Documentation broker: users API'
  slug: open-1fort-broker-users-api
- collection_type: open
  name: '1Fort API Documentation broker (v2): applications API'
  slug: open-1fort-broker-v2-applications-api
- collection_type: open
  name: '1Fort API Documentation broker (v2): clients API'
  slug: open-1fort-broker-v2-clients-api
- collection_type: open
  name: '1Fort API Documentation broker (v2): coverages API'
  slug: open-1fort-broker-v2-coverages-api
- collection_type: open
  name: '1Fort API Documentation broker (v2): email-templates API'
  slug: open-1fort-broker-v2-email-templates-api
- collection_type: open
  name: '1Fort API Documentation broker (v2): quote-policies API'
  slug: open-1fort-broker-v2-quote-policies-api
- collection_type: open
  name: '1Fort API Documentation broker (v2): quotes API'
  slug: open-1fort-broker-v2-quotes-api
- collection_type: open
  name: '1Fort API Documentation broker (v2): storefront API'
  slug: open-1fort-broker-v2-storefront-api
- collection_type: open
  name: '1Fort API Documentation broker (v2): team-users API'
  slug: open-1fort-broker-v2-team-users-api
- collection_type: open
  name: 1Fort API Documentation Business Admin API
  slug: open-1fort-business-admin-api
- collection_type: open
  name: 1Fort API Documentation Business API
  slug: open-1fort-business-api
- collection_type: open
  name: 1Fort API Documentation Business Broker Users API
  slug: open-1fort-business-broker-users-api
- collection_type: open
  name: 1Fort API Documentation Business User API
  slug: open-1fort-business-user-api
- collection_type: open
  name: 1Fort API Documentation Carrier API
  slug: open-1fort-carrier-api
- collection_type: open
  name: 1Fort API Documentation Checkout API
  slug: open-1fort-checkout-api
- collection_type: open
  name: 1Fort API Documentation Email AI Agent API
  slug: open-1fort-email-ai-agent-api
- collection_type: open
  name: 1Fort API Documentation Email AI Agent - Attachments API
  slug: open-1fort-email-ai-agent-attachments-api
- collection_type: open
  name: 1Fort API Documentation Email AI Agent - Businesses API
  slug: open-1fort-email-ai-agent-businesses-api
- collection_type: open
  name: 1Fort API Documentation Email AI Agent - Entities API
  slug: open-1fort-email-ai-agent-entities-api
- collection_type: open
  name: 1Fort API Documentation Email AI Agent - Markets API
  slug: open-1fort-email-ai-agent-markets-api
- collection_type: open
  name: 1Fort API Documentation Email AI Agent - Profiles API
  slug: open-1fort-email-ai-agent-profiles-api
- collection_type: open
  name: 1Fort API Documentation Email AI Agent - Reference Data API
  slug: open-1fort-email-ai-agent-reference-data-api
- collection_type: open
  name: 1Fort API Documentation Email AI API
  slug: open-1fort-email-ai-api
- collection_type: open
  name: '1Fort API Documentation email_ai (v2): attachments API'
  slug: open-1fort-email-ai-v2-attachments-api
- collection_type: open
  name: '1Fort API Documentation email_ai (v2): carriers API'
  slug: open-1fort-email-ai-v2-carriers-api
- collection_type: open
  name: '1Fort API Documentation email_ai (v2): coverage-types API'
  slug: open-1fort-email-ai-v2-coverage-types-api
- collection_type: open
  name: '1Fort API Documentation email_ai (v2): emails API'
  slug: open-1fort-email-ai-v2-emails-api
- collection_type: open
  name: '1Fort API Documentation email_ai (v2): gmail API'
  slug: open-1fort-email-ai-v2-gmail-api
- collection_type: open
  name: '1Fort API Documentation email_ai (v2): office365 API'
  slug: open-1fort-email-ai-v2-office365-api
- collection_type: open
  name: '1Fort API Documentation email_ai (v2): profiles API'
  slug: open-1fort-email-ai-v2-profiles-api
- collection_type: open
  name: '1Fort API Documentation email_ai (v2): wholesalers API'
  slug: open-1fort-email-ai-v2-wholesalers-api
- collection_type: open
  name: 1Fort API Documentation google_workspace (v2) google_workspace (v2) API
  slug: open-1fort-google-workspace-v2-api
- collection_type: open
  name: 1Fort API Documentation herald (v2) herald (v2) API
  slug: open-1fort-herald-v2-api
- collection_type: open
  name: 1Fort API Documentation indications (v2) indications (v2) API
  slug: open-1fort-indications-v2-api
- collection_type: open
  name: 1Fort API Documentation insurance (v2) insurance (v2) API
  slug: open-1fort-insurance-v2-api
- collection_type: open
  name: 1Fort API Documentation Invite API
  slug: open-1fort-invite-api
- collection_type: open
  name: 1Fort API Documentation Legal API
  slug: open-1fort-legal-api
- collection_type: open
  name: 1Fort API Documentation market (v2) market (v2) API
  slug: open-1fort-market-v2-api
- collection_type: open
  name: 1Fort API Documentation Markets API
  slug: open-1fort-markets-api
- collection_type: open
  name: 1Fort API Documentation Markets - Business API
  slug: open-1fort-markets-business-api
- collection_type: open
  name: 1Fort API Documentation office365 (v2) office365 (v2) API
  slug: open-1fort-office365-v2-api
- collection_type: open
  name: 1Fort API Documentation premium_finance (v2) premium_finance (v2) API
  slug: open-1fort-premium-finance-v2-api
- collection_type: open
  name: 1Fort API Documentation quote_ai (v2) quote_ai (v2) API
  slug: open-1fort-quote-ai-v2-api
- collection_type: open
  name: '1Fort API Documentation quote: applications API'
  slug: open-1fort-quote-applications-api
- collection_type: open
  name: '1Fort API Documentation quote: clients API'
  slug: open-1fort-quote-clients-api
- collection_type: open
  name: '1Fort API Documentation quote: quotes API'
  slug: open-1fort-quote-quotes-api
- collection_type: open
  name: '1Fort API Documentation quote (v2): application API'
  slug: open-1fort-quote-v2-application-api
- collection_type: open
  name: '1Fort API Documentation quote (v2): binders API'
  slug: open-1fort-quote-v2-binders-api
- collection_type: open
  name: '1Fort API Documentation quote (v2): checkout API'
  slug: open-1fort-quote-v2-checkout-api
- collection_type: open
  name: '1Fort API Documentation quote (v2): cios API'
  slug: open-1fort-quote-v2-cios-api
- collection_type: open
  name: '1Fort API Documentation quote (v2): coverages API'
  slug: open-1fort-quote-v2-coverages-api
- collection_type: open
  name: '1Fort API Documentation quote (v2): quote-policies API'
  slug: open-1fort-quote-v2-quote-policies-api
- collection_type: open
  name: '1Fort API Documentation quote (v2): quotes API'
  slug: open-1fort-quote-v2-quotes-api
- collection_type: open
  name: '1Fort API Documentation quote (v2): tasks API'
  slug: open-1fort-quote-v2-tasks-api
- collection_type: open
  name: 1Fort API Documentation Reports API
  slug: open-1fort-reports-api
- collection_type: open
  name: 1Fort API Documentation Reward API
  slug: open-1fort-reward-api
- collection_type: open
  name: 1Fort API Documentation Risk Manager API
  slug: open-1fort-risk-manager-api
- collection_type: open
  name: 1Fort API Documentation Sanity Check AI API
  slug: open-1fort-sanity-check-ai-api
- collection_type: open
  name: 1Fort API Documentation storefront (v2) storefront (v2) API
  slug: open-1fort-storefront-v2-api
- collection_type: open
  name: 1Fort API Documentation Stripe API
  slug: open-1fort-stripe-api
- collection_type: open
  name: 1Fort API Documentation Suggestion AI API
  slug: open-1fort-suggestion-ai-api
- collection_type: open
  name: 1Fort API Documentation treasury (v2) treasury (v2) API
  slug: open-1fort-treasury-v2-api
- collection_type: open
  name: 1Fort API Documentation User API
  slug: open-1fort-user-api
- collection_type: open
  name: '1Fort API Documentation user: default-access-role API'
  slug: open-1fort-user-default-access-role-api
common:
- group: commercial
  href: https://artifacts.apis.io/1fort/plans/1fort-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/1fort-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/1fort/capabilities/1fort-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/1fort-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/1fort/mcp/1fort-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/1fort-mcp.yml
- group: other
  href: https://artifacts.apis.io/1fort/overlays/1fort-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/1fort-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/1fort/agentic-access/1fort-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/1fort-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/1fort/security/1fort-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/1fort-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/1fort/security/1fort-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/1fort-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://1fort.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://api.1fort.com/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.1fort.com/api-docs
- group: operate
  title: ''
  type: Support
  url: https://help.1fort.com/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.1fort.com/en/
- group: company
  title: ''
  type: Blog
  url: https://1fort.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://1fort.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://1fort.ai/demo
- group: start
  title: ''
  type: Login
  url: https://app.1fort.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://1fort.ai/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://1fort.ai/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.1fort.com/
- group: auth
  title: ''
  type: Security
  url: https://1fort.ai/security
- group: auth
  title: ''
  type: Compliance
  url: https://security.1fort.com/
- group: agent
  href: https://artifacts.apis.io/1fort/llms/1fort-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/1fort-llms.txt
- group: agent
  href: https://artifacts.apis.io/1fort/well-known/1fort-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/1fort-well-known.yml
- group: auth
  href: https://artifacts.apis.io/1fort/well-known/1fort-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/1fort-security.txt
- group: auth
  href: https://artifacts.apis.io/1fort/security/1fort-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/1fort-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/1fort/lifecycle/1fort-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/1fort-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/1fort/lifecycle/1fort-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/1fort-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/1fort/conformance/1fort-conformance.yml
  title: ''
  type: Conformance
  url: conformance/1fort-conformance.yml
- group: agent
  href: https://artifacts.apis.io/1fort/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/1fort/authentication/1fort-authentication.yml
  title: ''
  type: Authentication
  url: authentication/1fort-authentication.yml
- group: design
  href: https://artifacts.apis.io/1fort/conventions/1fort-conventions.yml
  title: ''
  type: Conventions
  url: conventions/1fort-conventions.yml
- group: design
  href: https://artifacts.apis.io/1fort/errors/1fort-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/1fort-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/1fort/rate-limits/1fort-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/1fort-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/1fort/data-model/1fort-data-model.yml
  title: ''
  type: DataModel
  url: data-model/1fort-data-model.yml
- group: design
  href: https://artifacts.apis.io/1fort/asyncapi/1fort-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/1fort-webhooks.yml
- group: company
  title: ''
  type: Careers
  url: https://1fort.ai/careers
- group: company
  title: ''
  type: About
  url: https://1fort.ai/about
- group: company
  title: ''
  type: Partners
  url: https://1fort.ai/partners
- group: commercial
  href: https://artifacts.apis.io/1fort/terms/1fort-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/1fort-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/1fort/privacy/1fort-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/1fort-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/1fort/eligibility/1fort-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/1fort-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/1fort/ai-preferences/1fort-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/1fort-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/1fort/data-license/1fort-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/1fort-data-license.yml
created: '2026-08-05'
description: 1Fort is a New York City based insurtech platform that automates the commercial insurance workflow for brokers and agencies. Its AI "copilot" autofills submissions across 300+ coverages, quotes direct and wholesale markets, generates white-labeled proposals with side-by-side coverage comparisons and cross-sell recommendations, then processes binders, invoicing, premium finance, payments and payables through to ongoing policy servicing. Coverage lines span cyber, technology errors and omissions, professional liability, management liability, general liability and workers compensation. The platform runs on AWS, holds SOC 2 Type II, HIPAA and CCPA attestations, and exposes a large REST API at api.1fort.com whose Swagger 2.0 definition is published publicly at /api-docs — 574 operations across broker, application, quote, market, billing, checkout, storefront and Email AI Agent surfaces, plus inbound webhook receivers for Stripe, Ascend, Herald, Gmail and Office 365.
finops:
- has_sources: true
  method: derived
  name: 1Fort Finops
  primary_unit: add-on
  service_category: ''
  slug: 1fort-finops
  template: false
image: https://1fort.ai/favicon.ico
layout: provider
modified: '2026-08-05'
name: 1Fort
nav: Providers
network: true
overview: '1Fort publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 89 APIs, including agent_runtime (v2) API, Analytics API, application: applications API, and 86 more. Tagged areas include Insurance, Insurtech, Commercial Insurance, Cyber Insurance, and Insurance Broker.


  The 1Fort catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  1Fort''s developer surface includes documentation, API reference, support, engineering blog, pricing, signup flow, authentication, and 36 more developer resources.'
plans:
- name: 1Fort Plans Pricing
  plan_count: 6
  slug: 1fort-plans-pricing
- name: 1Fort Price Estimates
  plan_count: 0
  slug: 1fort-price-estimates
random_paper: 24
rate_limits:
- limit_count: 4
  name: 1Fort Rate Limits
  slug: 1fort-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: 1Fort API Rules
  rule_count: 58
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 13
  slug: 1fort-rules
score:
  band: strong
  composite: 66.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.93
      facet: regulatory
      mean: 16.6
      score: 29.5
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 57.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.28
  coverage:
    artifact_dirs: 36
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 31.8
    contract_quality: 56.7
    developer_ergonomics: 37.5
    discoverability: 73.2
    operational_transparency: 45.2
  previous_composite: 66.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 89
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 29.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 72.2
screenshot: https://apis.io/screenshots/1fort/1fort-2026-08-07T160647.png
security:
- kind: authentication
  name: 1Fort Authentication
  slug: 1fort-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: 1Fort Domain Security
  slug: 1fort-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: 1Fort Vulnerability Disclosure
  slug: 1fort-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: 1Fort Trust Center
  slug: 1fort-trust-center
  summary_line: SOC 2 Type II, HIPAA, CCPA
skill_count: 4
skills:
- name: Drive the 1Fort agent runtime to resolve a business and autofill a draft quote
  slug: 1fort-agent-runtime-autofill
- name: Reconcile billing and renew a policy
  slug: 1fort-billing-and-renewal
- name: Compare quotes, build the proposal, and bind
  slug: 1fort-quote-to-bind-and-proposal
- name: Submit a commercial insurance application for quotes
  slug: 1fort-submit-application-for-quotes
slug: 1fort
tags:
- Insurance
- Insurtech
- Commercial Insurance
- Cyber Insurance
- Insurance Broker
- Quoting
- Policy Management
- Premium Finance
- Payments
- Workflow Automation
- Artificial Intelligence
- AI Agents
website: https://1fort.ai/
---
