---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 46
  human_in_the_loop: 3
  name: Codag Agentic Access
  operation_count: 87
  slug: codag-agentic-access
  summary_line: 87 operations · 46 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.codag.ai
  baseurl_source: declared
  description: The Activate API from Codag — 2 operation(s) for activate.
  name: Codag Activate API
  phrasing_intents:
  - id: preview_activation_code_api_activate__code__get
    intent: Preview what an activation code grants
    question: What does this activation code give me before I sign in?
  - id: redeem_activation_code_api_activate__code__redeem_post
    intent: Redeem an activation code
    question: How do I redeem an activation code for PAYG or Enterprise?
  phrasing_ops: 2
  slug: codag-activate-api
- baseURL: https://api.codag.ai
  baseurl_source: declared
  description: The Admin API from Codag — 2 operation(s) for admin.
  name: Codag Admin API
  phrasing_intents:
  - id: list_activation_codes_api_admin_activation_codes_get
    intent: List activation codes
    question: Which activation codes have been issued to my users?
  - id: create_activation_code_api_admin_activation_codes_post
    intent: Create an activation code
    question: How do I generate a new activation code for a user?
  - id: revoke_activation_code_api_admin_activation_codes__code_id__delete
    intent: Revoke an activation code
    question: How do I invalidate an activation code that was issued by mistake?
  phrasing_ops: 3
  slug: codag-admin-api
- baseURL: https://api.codag.ai
  baseurl_source: declared
  description: The Anonymous API from Codag — 1 operation(s) for anonymous.
  name: Codag Anonymous API
  phrasing_intents:
  - id: anonymous_token_endpoint_v1_anonymous_token_post
    intent: Mint an anonymous token for compact calls
    question: How do I get a server-side token to call the free hosted compact endpoint?
  phrasing_ops: 1
  slug: codag-anonymous-api
- baseURL: https://api.codag.ai
  baseurl_source: declared
  description: The Auth API from Codag — 4 operation(s) for auth.
  name: Codag Auth API
  phrasing_intents:
  - id: google_login_api_auth_google_post
    intent: Sign in with Google
    question: How do I sign a user in with their Google account?
  - id: get_me_api_auth_me_get
    intent: Get the signed-in user
    question: Who am I signed in as?
  - id: update_me_api_auth_me_patch
    intent: Update my user profile
    question: Can I change my name in the system?
  - id: logout_api_auth_logout_post
    intent: Log out of the session
    question: How do I end my session?
  - id: mint_console_session_api_auth_console_session_post
    intent: Mint a short-lived console session
    question: How do I get a browser bearer token for the /v1/compact endpoint?
  phrasing_ops: 5
  slug: codag-auth-api
- baseURL: https://api.codag.ai
  baseurl_source: declared
  description: The billing API from Codag — 4 operation(s) for billing.
  name: Codag Billing API
  phrasing_intents:
  - id: get_billing_state_api_billing_state_get
    intent: Get current billing state and usage
    question: What plan is my organization on and how much have we used this billing period?
  - id: create_checkout_api_billing_checkout_post
    intent: Start a checkout for a plan
    question: How do I sign up for a new plan through the billing API?
  - id: create_credit_pack_checkout_api_billing_credits_checkout_post
    intent: Buy a prepaid credit pack
    question: How do I buy a prepaid credit pack for pay-as-you-go usage?
  - id: create_portal_api_billing_portal_post
    intent: Open the billing portal
    question: How do I open the billing portal for my organization?
  - id: create_monthly_switch_portal_api_billing_monthly_switch_portal_post
    intent: Switch an annual subscription to monthly
    question: How do I switch my annual subscription to monthly billing?
  - id: cancel_with_refund_api_billing_cancel_post
    intent: Cancel and refund a subscription
    question: Can I cancel my subscription and get a refund within the 14-day window?
  - id: stripe_webhook_api_billing_webhooks_stripe_post
    intent: Receive Stripe billing webhooks
    question: How does the billing system receive Stripe payment events?
  phrasing_ops: 7
  slug: codag-billing-api
- baseURL: https://api.codag.ai
  baseurl_source: declared
  description: The Capsule API from Codag — 1 operation(s) for capsule.
  name: Codag Capsule API
  phrasing_intents:
  - id: capsule_endpoint_v1_capsule_post
    intent: Compress log lines into a capsule
    question: Can I turn a stream of raw log lines into a capsule?
  phrasing_ops: 1
  slug: codag-capsule-api
- baseURL: https://api.codag.ai
  baseurl_source: declared
  description: The Cli API from Codag — 2 operation(s) for cli.
  name: Codag Cli API
  phrasing_intents:
  - id: cli_confirm_api_cli_confirm_post
    intent: Confirm a CLI user code
    question: How do I link a user code to my account from the CLI?
  - id: cli_deny_api_cli_deny_post
    intent: Deny a CLI user code
    question: What happens when a user clicks Deny on the CLI auth page?
  phrasing_ops: 2
  slug: codag-cli-api
- baseURL: https://api.codag.ai
  baseurl_source: declared
  description: The Compact API from Codag — 3 operation(s) for compact.
  name: Codag Compact API
  phrasing_intents:
  - id: compact_endpoint_v1_compact_post
    intent: Compress a stream of raw log lines
    question: How do I turn a long stream of raw log lines into a compact template?
  - id: compact_job_create_endpoint_v1_compact_jobs_post
    intent: Start a background log compression job
    question: Can I send a large log stream to be compressed in the background?
  - id: compact_job_get_endpoint_v1_compact_jobs__job_id__get
    intent: Get a log compression job
    question: Has my log compression job finished?
  phrasing_ops: 3
  slug: codag-compact-api
- baseURL: https://api.codag.ai
  baseurl_source: declared
  description: The Free API from Codag — 1 operation(s) for free.
  name: Codag Free API
  phrasing_intents:
  - id: free_compact_endpoint_v1_free_compact_post
    intent: Compress raw log lines into a template
    question: How do I compress a stream of raw log lines into a template?
  phrasing_ops: 1
  slug: codag-free-api
- baseURL: https://api.codag.ai
  baseurl_source: declared
  description: The Health API from Codag — 1 operation(s) for health.
  name: Codag Health API
  phrasing_intents:
  - id: health_health_get
    intent: Check the service health
    question: Is the service up and responding?
  phrasing_ops: 1
  slug: codag-health-api
- baseURL: https://api.codag.ai
  baseurl_source: declared
  description: The Incident Memory API from Codag — 3 operation(s) for incident memory.
  name: Codag Incident Memory API
  phrasing_intents:
  - id: incident_memory_search_endpoint_v1_incident_memory_search_post
    intent: Search incident memory capsules
    question: Can I find the incident capsule that matches a fingerprint or severity?
  - id: incident_memory_detail_endpoint_v1_incident_memory__incident_id__get
    intent: Get an incident memory capsule
    question: What does a specific incident memory capsule contain?
  - id: incident_memory_delete_endpoint_v1_incident_memory__incident_id__delete
    intent: Delete an incident memory capsule
    question: Can I delete an incident memory capsule?
  - id: incident_memory_raw_endpoint_v1_incident_memory__incident_id__raw_get
    intent: Get raw logs for an incident capsule
    question: Can I see the raw logs behind an incident capsule?
  phrasing_ops: 4
  slug: codag-incident-memory-api
- baseURL: https://api.codag.ai
  baseurl_source: declared
  description: The Install.sh API from Codag — 1 operation(s) for install.sh.
  name: Codag Install.sh API
  phrasing_intents:
  - id: install_script_redirect_install_sh_get
    intent: Get the install script redirect
    question: Where do I download the current installer?
  phrasing_ops: 1
  slug: codag-install-sh-api
- baseURL: https://api.codag.ai
  baseurl_source: declared
  description: The Internal API from Codag — 2 operation(s) for internal.
  name: Codag Internal API
  phrasing_intents:
  - id: internal_notifications_run_internal_notifications_run_post
    intent: Trigger the internal email engine
    question: How do I send the spike alert or weekly digest emails through the internal notification trigger?
  - id: export_training_pairs_internal_training_pairs_export_get
    intent: Export training pairs for LoRA distillation
    question: Where is the frontier training corpus exported for the LoRA v4 model?
  phrasing_ops: 2
  slug: codag-internal-api
- baseURL: https://api.codag.ai
  baseurl_source: declared
  description: The Onboard API from Codag — 2 operation(s) for onboard.
  name: Codag Onboard API
  phrasing_intents:
  - id: get_onboard_sources_api_onboard_sources_get
    intent: List log sources a user can onboard
    question: Which log sources have been warmed for my organization?
  - id: warm_endpoint_v1_onboard_warm_post
    intent: Pre-warm template cache from log lines
    question: How do I pre-warm the template cache from my historical logs?
  phrasing_ops: 2
  slug: codag-onboard-api
- baseURL: https://api.codag.ai
  baseurl_source: declared
  description: The Org API from Codag — 14 operation(s) for org.
  name: Codag Org API
  phrasing_intents:
  - id: get_current_org_api_org_get
    intent: Get the current organization
    question: Which organization is my API key scoped to?
  - id: update_current_org_api_org_patch
    intent: Update the current organization
    question: Can I rename my organization or turn alerts on?
  - id: list_current_org_keys_api_org_keys_get
    intent: List the current organization's API keys
    question: Which API keys does my organization have?
  - id: create_current_org_key_api_org_keys_post
    intent: Create an API key for the current organization
    question: How do I generate a new API key for my organization?
  - id: revoke_current_org_key_api_org_keys__key_id__delete
    intent: Revoke an API key of the current organization
    question: Can I revoke an API key my organization issued?
  - id: list_current_org_members_api_org_members_get
    intent: List the current organization's members
    question: Who are the members of my organization?
  - id: remove_current_org_member_api_org_members__user_id__delete
    intent: Remove a member from the current organization
    question: How do I remove someone from my organization?
  - id: list_current_org_invites_api_org_invites_get
    intent: List the current organization's invites
    question: Which invites have been sent to my organization?
  phrasing_ops: 17
  slug: codag-org-api
- baseURL: https://api.codag.ai
  baseurl_source: declared
  description: The Orgs API from Codag — 13 operation(s) for orgs.
  name: Codag Orgs API
  phrasing_intents:
  - id: list_my_orgs_api_orgs_get
    intent: List my organizations
    question: Which organizations do I belong to?
  - id: create_org_api_orgs_post
    intent: Create an organization
    question: How do I create a new organization?
  - id: self_serve_create_org_api_orgs_self_serve_post
    intent: Create my first organization
    question: How does a new user create their first org through the signup flow?
  - id: get_domain_match_api_orgs_domain_match_get
    intent: Check if my domain has a workspace
    question: Is there an existing organization for my email domain?
  - id: get_org_api_orgs__slug__get
    intent: Get an organization
    question: What are the details of a given organization?
  - id: update_org_api_orgs__slug__patch
    intent: Rename or rename an organization
    question: How do I rename an organization?
  - id: list_keys_api_orgs__slug__keys_get
    intent: List an organization's API keys
    question: Which API keys does my organization have?
  - id: create_key_api_orgs__slug__keys_post
    intent: Create an API key for an organization
    question: How do I generate a new API key for my organization?
  phrasing_ops: 18
  slug: codag-orgs-api
- baseURL: https://api.codag.ai
  baseurl_source: declared
  description: The Parse API from Codag — 1 operation(s) for parse.
  name: Codag Parse API
  phrasing_intents:
  - id: parse_endpoint_v1_parse_post
    intent: Parse raw log lines into templates
    question: How do I turn a batch of raw log lines into reusable templates?
  phrasing_ops: 1
  slug: codag-parse-api
- baseURL: https://api.codag.ai
  baseurl_source: declared
  description: The Whoami API from Codag — 1 operation(s) for whoami.
  name: Codag Whoami API
  phrasing_intents:
  - id: whoami_endpoint_v1_whoami_get
    intent: Show my user and selected org
    question: Which Codag user am I authenticated as?
  phrasing_ops: 1
  slug: codag-whoami-api
- baseURL: https://api.codag.ai
  baseurl_source: declared
  description: The Oauth API from Codag — 2 operation(s) for oauth.
  name: Codag OAUTH API
  phrasing_intents:
  - id: device_code_endpoint_oauth_device_code_post
    intent: Request a device code pair
    question: How do I start a device flow without signing in?
  - id: token_endpoint_oauth_token_post
    intent: Exchange a device code for a token
    question: How do I get an access token once I have a device code?
  phrasing_ops: 2
  slug: codag-oauth-api
- baseURL: https://api.codag.ai
  baseurl_source: declared
  description: The agent-cost API from Codag — 12 operation(s) for agent-cost.
  name: Codag Agent Cost API
  phrasing_intents:
  - id: reduce_action_v1_actions_reduce_post
    intent: Reduce a tool result into a template
    question: Can I shrink a large tool result down to a reusable template without keeping its content?
  - id: record_metrics_v1_metrics_batch_post
    intent: Record agent usage metrics
    question: How do I send usage metrics from my agent back to the platform?
  - id: usage_summary_v1_usage_summary_get
    intent: Get a usage summary
    question: What have I used so far this month?
  - id: usage_timeseries_v1_usage_timeseries_get
    intent: Get usage over time
    question: How has my usage trended over the last 30 days?
  - id: usage_breakdown_v1_usage_breakdown_get
    intent: Break down usage by dimension
    question: Which actions or models am I using most?
  - id: usage_reliability_v1_usage_reliability_get
    intent: Check usage reliability
    question: Is my usage data reliable over a given period?
  - id: trial_report_v1_trials_report_get
    intent: Get a trial report
    question: What does the trial report cover?
  - id: model_prices_v1_model_prices_get
    intent: Get model prices
    question: What are the model prices for my workspace?
  phrasing_ops: 13
  slug: codag-agent-cost-api
artifact_total: 50
collections:
- collection_type: open
  name: infra-logs templater Activate API
  slug: open-codag-activate-api
- collection_type: open
  name: infra-logs templater Activate Admin API
  slug: open-codag-admin-api
- collection_type: open
  name: infra-logs templater Activate Anonymous API
  slug: open-codag-anonymous-api
- collection_type: open
  name: infra-logs templater Activate Auth API
  slug: open-codag-auth-api
- collection_type: open
  name: infra-logs templater Activate billing API
  slug: open-codag-billing-api
- collection_type: open
  name: infra-logs templater Activate Capsule API
  slug: open-codag-capsule-api
- collection_type: open
  name: infra-logs templater Activate Cli API
  slug: open-codag-cli-api
- collection_type: open
  name: infra-logs templater Activate Compact API
  slug: open-codag-compact-api
- collection_type: open
  name: infra-logs templater Activate Free API
  slug: open-codag-free-api
- collection_type: open
  name: infra-logs templater Activate Health API
  slug: open-codag-health-api
- collection_type: open
  name: infra-logs templater Activate Incident Memory API
  slug: open-codag-incident-memory-api
- collection_type: open
  name: infra-logs templater Activate Install.sh API
  slug: open-codag-install-sh-api
- collection_type: open
  name: infra-logs templater Activate Internal API
  slug: open-codag-internal-api
- collection_type: open
  name: infra-logs templater Activate Oauth API
  slug: open-codag-oauth-api
- collection_type: open
  name: infra-logs templater Activate Onboard API
  slug: open-codag-onboard-api
- collection_type: open
  name: infra-logs templater Activate Org API
  slug: open-codag-org-api
- collection_type: open
  name: infra-logs templater Activate Orgs API
  slug: open-codag-orgs-api
- collection_type: open
  name: infra-logs templater Activate Parse API
  slug: open-codag-parse-api
- collection_type: open
  name: infra-logs templater Activate Whoami API
  slug: open-codag-whoami-api
common:
- group: commercial
  href: https://artifacts.apis.io/codag/plans/codag-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codag-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/codag/capabilities/codag-capability-edges.yml
  title: Codag Business Capability Map
  type: CapabilityMap
  url: capabilities/codag-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/codag/overlays/codag-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/codag-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/codag/agentic-access/codag-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/codag-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://codag.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://codag.ai/docs
- group: docs
  title: ''
  type: Documentation
  url: https://codag.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://codag.ai/docs/rest-api.html
- group: start
  title: ''
  type: GettingStarted
  url: https://codag.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://codag.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://codag.ai/support
- group: commercial
  title: ''
  type: Pricing
  url: https://codag.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://console.codag.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://codag.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://codag.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/codag-megalith
- group: build
  href: https://artifacts.apis.io/codag/packages/codag-packages.yml
  title: ''
  type: Packages
  url: packages/codag-packages.yml
- group: build
  href: https://artifacts.apis.io/codag/packages/codag-packages.yml
  title: ''
  type: SDKs
  url: packages/codag-packages.yml
- group: build
  href: https://artifacts.apis.io/codag/cli/codag-cli.yml
  title: ''
  type: CLI
  url: cli/codag-cli.yml
- group: agent
  href: https://artifacts.apis.io/codag/mcp/codag-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/codag-mcp.yml
- group: agent
  href: https://artifacts.apis.io/codag/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/codag/llms/codag-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codag-llms.txt
- group: agent
  href: https://artifacts.apis.io/codag/well-known/codag-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/codag-well-known.yml
- group: auth
  href: https://artifacts.apis.io/codag/well-known/codag-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codag-security.txt
- group: auth
  href: https://artifacts.apis.io/codag/authentication/codag-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codag-authentication.yml
- group: design
  href: https://artifacts.apis.io/codag/conventions/codag-conventions.yml
  title: ''
  type: Conventions
  url: conventions/codag-conventions.yml
- group: design
  href: https://artifacts.apis.io/codag/errors/codag-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/codag-problem-types.yml
- group: design
  href: https://artifacts.apis.io/codag/conformance/codag-conformance.yml
  title: ''
  type: Conformance
  url: conformance/codag-conformance.yml
- group: design
  href: https://artifacts.apis.io/codag/lifecycle/codag-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/codag-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/codag/changelog/codag-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/codag-changelog.yml
- group: start
  href: https://artifacts.apis.io/codag/sandbox/codag-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/codag-sandbox.yml
- group: design
  href: https://artifacts.apis.io/codag/data-model/codag-data-model.yml
  title: ''
  type: DataModel
  url: data-model/codag-data-model.yml
- group: auth
  href: https://artifacts.apis.io/codag/security/codag-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/codag-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://codag.ai/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/codag/security/codag-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codag-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/codag/terms/codag-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/codag-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/codag/privacy/codag-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/codag-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/codag/eligibility/codag-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/codag-eligibility.yml
created: '2026-07-17'
description: Codag is a Y Combinator (Summer 2026) developer-tools company building drop-in log compression for AI agents. It takes oversized infrastructure logs — from Kubernetes, Docker, AWS CloudWatch, Vercel, Railway, Datadog, Sentry, syslog and unstructured sources — and returns only the lines that matter as schema-valid JSON, ranked into patterns where every kept line cites a real log line number so nothing is summarized away or invented. This lets coding agents like Claude, Codex and Cursor debug from the evidence that matters at roughly 95% fewer tokens without exhausting their context window. Codag ships as a hosted HTTPS API (/v1/compact), an open-source Go CLI, and an MCP server, with a deterministic Rust log-templating engine (codag-drain) as the free/fallback path.
finops:
- has_sources: true
  method: derived
  name: Codag Finops
  primary_unit: credit
  service_category: ''
  slug: codag-finops
  template: false
image: https://codag.ai/socialpreview.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 3 tools listed.
  name: Codag MCP Server
  slug: codag
modified: '2026-07-18'
name: Codag
nav: Providers
network: true
overview: 'Codag publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Activate API, Admin API, Anonymous API, and 17 more. Tagged areas include Company, Developer Tools, Logging, Observability, and Log Compression.


  The Codag catalog on APIs.io includes 1 Spectral governance ruleset.


  Codag''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 31 more developer resources.'
plans:
- name: Codag Plans Pricing
  plan_count: 3
  slug: codag-plans-pricing
- name: Codag Price Estimates
  plan_count: 0
  slug: codag-price-estimates
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Codag API Rules
  rule_count: 43
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 4
  slug: codag-rules
score:
  band: strong
  composite: 58.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.4
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 48.3
    developer_ergonomics: 80.8
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 58.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 20
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/codag/codag-2026-07-25T205856.png
security:
- kind: authentication
  name: Codag Authentication
  slug: codag-authentication
  summary_line: http/oauth2/apiKey · 4 schemes
- kind: domain-security
  name: Codag Domain Security
  slug: codag-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Codag Vulnerability Disclosure
  slug: codag-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: Compress logs for an AI agent with Codag
  slug: codag-compact-logs
  url: https://artifacts.apis.io/codag/skills/codag-compact-logs.md
- name: Provision and rotate Codag org API keys
  slug: codag-manage-org-keys
  url: https://artifacts.apis.io/codag/skills/codag-manage-org-keys.md
slug: codag
tags:
- Company
- Developer Tools
- Logging
- Observability
- Log Compression
- AI Agents
- MCP
- LLM Tooling
- Debugging
- Y Combinator
website: https://codag.ai/
---
