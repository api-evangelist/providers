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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 72.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 6
  name: HookPulse Agentic Access
  operation_count: 60
  slug: hookpulse-agentic-access
  summary_line: 60 operations · 27 acting · 6 human-in-the-loop
api_count: 2
apis:
- baseURL: https://hookpulse.net
  baseurl_source: spec
  conformant_ops: 0
  description: The Apis.json API from HookPulse — 1 operation(s) for apis.json.
  name: HookPulse Apis.json API
  phrasing_intents:
  - id: get_apis_json
    intent: Get the APIs.json index
    question: Where is the index of public APIs that APIs.io harvests?
  phrasing_ops: 1
  slug: hookpulse-apis-json-api
- baseURL: https://hookpulse.net
  baseurl_source: spec
  description: The Auth API from HookPulse — 4 operation(s) for auth.
  name: HookPulse Auth API
  phrasing_intents:
  - id: post_api_auth_start
    intent: Send a sign-in code by email
    question: How do I get a six-digit code to sign in or create an account?
  - id: post_api_auth_verify
    intent: Verify the sign-in code and claim the trial
    question: How do I exchange the code I received by email for a session?
  - id: post_api_auth_claim
    intent: Move a guest's monitors to my account
    question: How do I move the monitors from a guest account into my signed-in account?
  - id: post_api_auth_logout
    intent: Log out of the current session
    question: How do I invalidate my current session?
  - id: get_api_auth_bootstrap
    intent: Prepare the browser for global sign-in
    question: How do I get a CSRF token and context for global sign-in?
  - id: post_api_auth_pwa_install
    intent: Install a personal app
    question: How do I install a personal app with a signed PIN?
  - id: post_api_auth_pwa_restore
    intent: Restore an installed personal app
    question: How do I restore a personal app with its signed PIN?
  - id: get_api_auth_pwa_manifest
    intent: Read the private installation manifest
    question: How do I read the private manifest of an installed personal app?
  phrasing_ops: 11
  slug: hookpulse-auth-api
- baseURL: https://hookpulse.net
  baseurl_source: spec
  conformant_ops: 0
  description: The Billing API from HookPulse — 1 operation(s) for billing.
  name: HookPulse Billing API
  phrasing_intents:
  - id: billing
    intent: Check billing allowance and prices
    question: What is my free allowance and the prices in force?
  phrasing_ops: 1
  slug: hookpulse-billing-api
- baseURL: https://hookpulse.net
  baseurl_source: spec
  description: The Contact API from HookPulse — 1 operation(s) for contact.
  name: HookPulse Contact API
  phrasing_intents:
  - id: contact
    intent: Contact support
    question: How do I send a message to Hookpulse support?
  phrasing_ops: 1
  slug: hookpulse-contact-api
- baseURL: https://hookpulse.net
  baseurl_source: spec
  description: The Credito API from HookPulse — 1 operation(s) for credito.
  name: HookPulse Credito API
  phrasing_intents:
  - id: post_api_credito
    intent: Buy prepaid credit with a payment
    question: How do I buy prepaid credit by paying a set amount in dollars?
  - id: get_api_credito
    intent: Check prepaid credit balance and movements
    question: What is my current prepaid credit balance and recent movements?
  - id: get_api_credito_x402_saude
    intent: Check the x402 verifier health
    question: Is the x402 verifier working and what tasks are pending?
  - id: get_api_credito_barrados_saude
    intent: List people blocked on the site in the last 24 hours
    question: Who paid and got blocked on this site in the last 24 hours?
  - id: get_api_credito_conta
    intent: Get the session account's credit balance
    question: What is the balance of the account I am signed in as?
  - id: post_api_credito_conta
    intent: Link bought credit to the session account
    question: How do I link credit I bought without an account to my signed-in account?
  - id: get_api_credito_indicacao
    intent: Get the referral link and progress
    question: What is my referral link and how many people have I invited?
  - id: post_api_credito_indicacao
    intent: Record a referral invite
    question: How do I record that a friend joined through my referral link?
  phrasing_ops: 15
  slug: hookpulse-credito-api
- baseURL: https://hookpulse.net
  baseurl_source: spec
  conformant_ops: 0
  description: The Endpoints API from HookPulse — 3 operation(s) for endpoints.
  name: HookPulse Endpoints API
  phrasing_intents:
  - id: list_endpoints
    intent: List my dead-man switch monitors
    question: Which of my dead-man switch monitors are alerting?
  - id: create_endpoint
    intent: Create a dead-man switch monitor
    question: How do I set up a dead-man switch that alerts if my site goes silent?
  - id: get_endpoint
    intent: Get one monitor's state
    question: Is a particular monitor alerting right now?
  - id: patch_api_endpoints_by_id
    intent: Change a dead-man switch's settings
    question: How do I change the alert email on an existing monitor?
  - id: delete_endpoint
    intent: Deactivate a dead-man switch
    question: How do I stop a dead-man switch from alerting?
  - id: list_events
    intent: List a monitor's received pings
    question: When did my monitor last receive a ping?
  - id: check_site
    intent: Check a site's response now
    question: How do I check a site right now instead of waiting for the next scheduled ping?
  phrasing_ops: 7
  slug: hookpulse-endpoints-api
- baseURL: https://hookpulse.net
  baseurl_source: spec
  description: The Guest API from HookPulse — 1 operation(s) for guest.
  name: HookPulse Guest API
  phrasing_intents:
  - id: create_guest
    intent: Create a guest account to own monitors
    question: How do I get a guest token to own monitors?
  phrasing_ops: 1
  slug: hookpulse-guest-api
- baseURL: https://hookpulse.net
  baseurl_source: spec
  conformant_ops: 1
  description: The Health API from HookPulse — 1 operation(s) for health.
  name: HookPulse Health API
  phrasing_intents:
  - id: health
    intent: Check liveness and deployed build
    question: Is the Hookpulse service up right now?
  phrasing_ops: 1
  slug: hookpulse-health-api
- baseURL: https://hookpulse.net
  baseurl_source: spec
  conformant_ops: 1
  description: The HookPulse API from HookPulse — 1 operation(s) for hookpulse.
  name: HookPulse Hook Pulse API
  phrasing_intents:
  - id: api_index
    intent: Browse the full Hook Pulse API surface
    question: What endpoints does the Hook Pulse API offer?
  phrasing_ops: 1
  slug: hookpulse-hookpulse-api
- baseURL: https://hookpulse.net
  baseurl_source: spec
  description: The In API from HookPulse — 1 operation(s) for in.
  name: HookPulse In API
  phrasing_intents:
  - id: ping_ingest
    intent: Ping an ingest URL to prove it is alive
    question: How do I ping an ingest URL to keep it alive without sending credentials?
  - id: post_in_by_id
    intent: Record a job status and latency at an ingest URL
    question: Can I send a job's status and latency to an ingest URL?
  - id: ping_slug
    intent: Create a monitor by pinging a slug
    question: How do I create a monitor by pinging a slug name?
  - id: signal_slug
    intent: Send a start, fail or exit-code signal to a slug
    question: How do I send a start signal to a monitor identified by slug?
  - id: signal_start
    intent: Record that a routine started
    question: How do I tell the monitor that a routine started?
  - id: signal_fail
    intent: Record that a routine failed
    question: How do I tell the monitor that a routine failed?
  - id: signal_exit_code
    intent: Record a routine's exit code
    question: How do I send a shell exit code from a script to a monitor?
  phrasing_ops: 7
  slug: hookpulse-in-api
- baseURL: https://hookpulse.net
  baseurl_source: spec
  description: The Mcp API from HookPulse — 1 operation(s) for mcp.
  name: HookPulse MCP API
  phrasing_intents:
  - id: post_mcp
    intent: Connect to the MCP server over HTTP
    question: How do I plug my client into the MCP server over HTTP?
  phrasing_ops: 1
  slug: hookpulse-mcp-api
- baseURL: https://hookpulse.net
  baseurl_source: spec
  description: The Me API from HookPulse — 1 operation(s) for me.
  name: HookPulse Me API
  phrasing_intents:
  - id: get_api_me
    intent: Get my account and trial state
    question: Which account is my session signed into?
  phrasing_ops: 1
  slug: hookpulse-me-api
- baseURL: https://hookpulse.net
  baseurl_source: spec
  conformant_ops: 1
  description: The Metrics API from HookPulse — 1 operation(s) for metrics.
  name: HookPulse Metrics API
  phrasing_intents:
  - id: get_api_metrics
    intent: Get app usage and finance metrics
    question: How many visits and usage did my app get in the last 7 days?
  phrasing_ops: 1
  slug: hookpulse-metrics-api
- baseURL: https://hookpulse.net
  baseurl_source: spec
  description: The Okf API from HookPulse — 1 operation(s) for okf.
  name: HookPulse Okf API
  phrasing_intents:
  - id: get_okf_by_arquivo
    intent: Read an OKF bundle by arquivo
    question: How do I read an Open Knowledge Format bundle from Hookpulse?
  phrasing_ops: 1
  slug: hookpulse-okf-api
- baseURL: https://hookpulse.net
  baseurl_source: spec
  description: The S API from HookPulse — 2 operation(s) for s.
  name: HookPulse S API
  phrasing_intents:
  - id: get_s_by_token_json
    intent: Get the status dashboard as JSON
    question: Is my webhook feed up, as a JSON summary?
  - id: get_s_by_token_rss
    intent: Get the status dashboard as RSS
    question: Can I read my feed status in a feed reader?
  - id: get_s_by_token
    intent: Open the status dashboard as a page
    question: Where is the link I send my team to check feed status?
  - id: get_s_by_token_metrics
    intent: Get the status dashboard as Prometheus metrics
    question: Can I scrape my feed status for alerting?
  - id: get_s_by_token_by_monitor_svg
    intent: Get one monitor's badge as SVG
    question: Can I put a monitor's status badge in my README?
  phrasing_ops: 5
  slug: hookpulse-s-api
- baseURL: https://hookpulse.net
  baseurl_source: spec
  description: The Status Feed API from HookPulse — 1 operation(s) for status feed.
  name: HookPulse Status Feed API
  phrasing_intents:
  - id: status_feed_url
    intent: Get the public status feed URL
    question: Where can I share a public link to my monitor status dashboard?
  - id: status_feed_rotate
    intent: Rotate the status feed token
    question: How do I invalidate the old status feed link?
  phrasing_ops: 2
  slug: hookpulse-status-feed-api
- baseURL: https://hookpulse.net
  baseurl_source: spec
  conformant_ops: 0
  description: The Templates API from HookPulse — 1 operation(s) for templates.
  name: HookPulse Templates API
  phrasing_intents:
  - id: list_templates
    intent: List the alert ingestion templates
    question: What does Hookpulse send to my alert URL when an alert is missed?
  phrasing_ops: 1
  slug: hookpulse-templates-api
- baseURL: https://hookpulse.net
  baseurl_source: spec
  description: The Visit API from HookPulse — 1 operation(s) for visit.
  name: HookPulse Visit API
  phrasing_intents:
  - id: post_api_visit
    intent: Ping the visit counter from the interface
    question: How does the interface record a visit to the page?
  phrasing_ops: 1
  slug: hookpulse-visit-api
- baseURL: https://hookpulse.net
  baseurl_source: spec
  description: The .well Known API from HookPulse — 1 operation(s) for .well known.
  name: HookPulse .well Known API
  phrasing_intents:
  - id: get_well_known_by_arquivo
    intent: Get a machine discovery document
    question: Where is the API catalog linkset for machine discovery?
  phrasing_ops: 1
  slug: hookpulse-well-known-api
- baseURL: https://hookpulse.net
  baseurl_source: declared
  description: The Account API from HookPulse — 7 operation(s) for account.
  name: HookPulse Account API
  phrasing_intents:
  - id: get_api_account_profile
    intent: Read my account profile
    question: What name, locale and time zone does my account use?
  - id: get_api_account_avatar
    intent: Get my account profile photo
    question: Where do I get my account's profile picture?
  - id: get_api_account_keys
    intent: List my API keys
    question: Which API keys do I have for agents and scripts?
  - id: post_api_account_keys_create
    intent: Create an API key for agents and scripts
    question: How do I generate an API key for an agent or script?
  - id: post_api_account_keys_revoke
    intent: Revoke an API key
    question: How do I stop an API key from working?
  - id: get_api_account_apps
    intent: List apps connected to my account
    question: Which apps have signed in to my account?
  - id: post_api_account_apps_revoke
    intent: Disconnect an app from my account
    question: How do I disconnect an app from my account?
  - id: get_api_account_callouts
    intent: List closed notices
    question: Which notices have I closed in this product?
  phrasing_ops: 10
  slug: hookpulse-account-api
- baseURL: https://hookpulse.net
  baseurl_source: declared
  conformant_ops: 0
  description: The Agent.json API from HookPulse — 1 operation(s) for agent.json.
  name: HookPulse Agent.json API
  phrasing_intents:
  - id: get_agent_json
    intent: Get the agent's identity and skills
    question: What does my agent card say about its name and provider?
  phrasing_ops: 1
  slug: hookpulse-agent-json-api
- baseURL: https://hookpulse.net
  baseurl_source: declared
  description: The Erro Cliente API from HookPulse — 1 operation(s) for erro cliente.
  name: HookPulse Erro Cliente API
  phrasing_intents:
  - id: post_api_erro_cliente
    intent: Report a browser UI error
    question: How do I report a JavaScript error from the browser?
  phrasing_ops: 1
  slug: hookpulse-erro-cliente-api
- baseURL: https://hookpulse.net
  baseurl_source: declared
  description: The Funil API from HookPulse — 3 operation(s) for funil.
  name: HookPulse Funil API
  phrasing_intents:
  - id: post_api_funil
    intent: Report funnel steps from the browser
    question: How does the page report funnel steps like page views and buy clicks?
  - id: get_api_funil_arquivos
    intent: List funnel journal days kept
    question: Which funnel journal days does this app keep?
  - id: get_api_funil_arquivo
    intent: Read one funnel journal day
    question: Can I read a funnel journal day as NDJSON?
  phrasing_ops: 3
  slug: hookpulse-funil-api
- baseURL: https://hookpulse.net
  baseurl_source: declared
  description: The Github API from HookPulse — 2 operation(s) for github.
  name: HookPulse GitHub API
  phrasing_intents:
  - id: post_api_github_runs
    intent: Report a scheduled workflow run
    question: How do I report a scheduled workflow run to HookPulse?
  - id: post_api_github_app_webhook
    intent: Receive scheduled run events from the GitHub App
    question: How does the GitHub App report scheduled runs to HookPulse?
  phrasing_ops: 2
  slug: hookpulse-github-api
- baseURL: https://hookpulse.net
  baseurl_source: declared
  description: The Import API from HookPulse — 1 operation(s) for import.
  name: HookPulse Import API
  phrasing_intents:
  - id: import_crontab
    intent: Import a crontab as monitors
    question: How do I turn my crontab lines into monitors?
  phrasing_ops: 1
  slug: hookpulse-import-api
- baseURL: https://hookpulse.net
  baseurl_source: declared
  description: The Ingest Key API from HookPulse — 1 operation(s) for ingest key.
  name: HookPulse Ingest Key API
  phrasing_intents:
  - id: ingest_key
    intent: Get the ingest key for check-in pings
    question: How do I get the key a ping needs to create its own monitor?
  - id: ingest_key_rotate
    intent: Rotate the ingest key
    question: How do I revoke the old ingest key so pings can't create new monitors?
  phrasing_ops: 2
  slug: hookpulse-ingest-key-api
- baseURL: https://hookpulse.net
  baseurl_source: declared
  description: The Pagamento API from HookPulse — 1 operation(s) for pagamento.
  name: HookPulse Pagamento API
  phrasing_intents:
  - id: post_api_pagamento_aberto
    intent: Report a payment prompt view
    question: How do I report that a payment prompt became visible?
  phrasing_ops: 1
  slug: hookpulse-pagamento-api
- baseURL: https://hookpulse.net
  baseurl_source: declared
  conformant_ops: 1
  description: The Partners API from HookPulse — 1 operation(s) for partners.
  name: HookPulse Partners API
  phrasing_intents:
  - id: get_api_partners
    intent: List ad packages and pending campaigns
    question: What ad packages are available and how much do they cost?
  - id: post_api_partners
    intent: Submit and pay for an ad package
    question: How do I buy a fixed-price ad package?
  phrasing_ops: 2
  slug: hookpulse-partners-api
- baseURL: https://hookpulse.net
  baseurl_source: declared
  conformant_ops: 1
  description: The Plans API from HookPulse — 4 operation(s) for plans.
  name: HookPulse Plans API
  phrasing_intents:
  - id: list_plans
    intent: List plans and my active plan
    question: Which plans are available to buy?
  - id: buy_plan
    intent: Buy a plan for my account
    question: How do I buy the Starter plan for my account?
  - id: cancel_plan
    intent: Cancel my active plan
    question: How do I stop paying for my plan subscription?
  - id: post_api_plans_by_plan_grace
    intent: Take the free-days offer after canceling
    question: Can I take the free days offered after canceling my plan?
  phrasing_ops: 4
  slug: hookpulse-plans-api
- baseURL: https://hookpulse.net
  baseurl_source: declared
  conformant_ops: 0
  description: The Pricing API from HookPulse — 1 operation(s) for pricing.
  name: HookPulse Pricing API
  phrasing_intents:
  - id: get_api_pricing
    intent: See current prices and free allowances
    question: What does the current plan cost and how much free allowance do I get?
  phrasing_ops: 1
  slug: hookpulse-pricing-api
- baseURL: https://hookpulse.net
  baseurl_source: declared
  conformant_ops: 0
  description: The Sites API from HookPulse — 1 operation(s) for sites.
  name: HookPulse Sites API
  phrasing_intents:
  - id: list_sites
    intent: Get the state of every monitored site
    question: Which of my monitored sites last checked in?
  phrasing_ops: 1
  slug: hookpulse-sites-api
- baseURL: https://hookpulse.net
  baseurl_source: declared
  conformant_ops: 1
  description: The Vitrine API from HookPulse — 4 operation(s) for vitrine.
  name: HookPulse Vitrine API
  phrasing_intents:
  - id: get_api_vitrine
    intent: Read the product's public vitrine numbers
    question: How many agents and surfaces does the product have, according to the public vitrine?
  - id: get_api_vitrine_operador
    intent: Read the operator panel vitrine
    question: What does the operator panel see for the product?
  - id: get_api_vitrine_painel
    intent: Read the house panel vitrine
    question: What does the GM see on the house panel?
  - id: get_api_vitrine_cursores
    intent: Read per-product check-in cursors
    question: When did each product last check in, and when did its 5xxs start?
  phrasing_ops: 4
  slug: hookpulse-vitrine-api
- baseURL: https://hookpulse.net
  baseurl_source: declared
  description: The Newsletter API from HookPulse — 2 operation(s) for newsletter.
  name: HookPulse Newsletter API
  phrasing_intents:
  - id: get_api_newsletter
    intent: Read my email advertising consent
    question: Is my email on the newsletter mailing list?
  - id: put_api_newsletter
    intent: Allow or stop advertising emails
    question: How do I opt into the newsletter?
  - id: post_api_newsletter_cancelar
    intent: Withdraw newsletter consent by link
    question: Can I unsubscribe from the newsletter by email link?
  phrasing_ops: 3
  slug: hookpulse-newsletter-api
- baseURL: https://hookpulse.net
  baseurl_source: declared
  description: The X402 API from HookPulse — 1 operation(s) for x402.
  name: HookPulse X402 API
  phrasing_intents:
  - id: get_api_x402_check
    intent: Probe a single URL once
    question: How do I check a site once to see if it's up and get its response time?
  phrasing_ops: 1
  slug: hookpulse-x402-api
artifact_total: 61
asyncapis:
- description: ''
  name: Hookpulse Webhooks
  slug: hookpulse-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/hookpulse/finops/hookpulse-finops.yml
  title: ''
  type: FinOps
  url: finops/hookpulse-finops.yml
- group: design
  href: https://artifacts.apis.io/hookpulse/rules/hookpulse-rules.yml
  title: ''
  type: Spectral
  url: rules/hookpulse-rules.yml
- group: design
  href: https://artifacts.apis.io/hookpulse/json-ld/hookpulse-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hookpulse-context.jsonld
- group: design
  href: https://artifacts.apis.io/hookpulse/vocabulary/hookpulse-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hookpulse-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/hookpulse/changelog/hookpulse-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hookpulse-changelog.yml
- group: other
  href: https://artifacts.apis.io/hookpulse/a2a/hookpulse-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hookpulse-a2a.yml
- group: other
  href: https://artifacts.apis.io/hookpulse/hosts/hookpulse-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hookpulse-hosts.yml
- group: build
  href: https://artifacts.apis.io/hookpulse/integrations/hookpulse-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hookpulse-integration-edges.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://hookpulse.net/status
- group: docs
  title: ''
  type: Documentation
  url: https://hookpulse.net/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hookpulse.net/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://hookpulse.net/changelog
- group: other
  href: https://artifacts.apis.io/hookpulse/capabilities/hookpulse-capability-edges.yml
  title: HookPulse Business Capability Map
  type: CapabilityMap
  url: capabilities/hookpulse-capability-edges.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://hookpulse.net/mcp
- group: company
  title: ''
  type: Website
  url: https://hookpulse.net
- group: auth
  href: https://artifacts.apis.io/hookpulse/security/hookpulse-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hookpulse-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://hookpulse.net/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/hookpulse/security/hookpulse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hookpulse-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/hookpulse/agentic-access/hookpulse-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hookpulse-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hookpulse/authentication/hookpulse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hookpulse-authentication.yml
- group: agent
  href: https://artifacts.apis.io/hookpulse/mcp/hookpulse-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hookpulse-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hookpulse/well-known/hookpulse-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hookpulse-well-known.yml
- group: auth
  href: https://artifacts.apis.io/hookpulse/well-known/hookpulse-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hookpulse-security.txt
- group: other
  title: ''
  type: APIsJson
  url: https://hookpulse.net/apis.json
- group: agent
  href: https://artifacts.apis.io/hookpulse/llms/hookpulse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hookpulse-llms.txt
- group: other
  href: https://artifacts.apis.io/hookpulse/overlays/hookpulse-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hookpulse-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/hookpulse/conformance/hookpulse-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hookpulse-conformance.yml
- group: design
  href: https://artifacts.apis.io/hookpulse/errors/hookpulse-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hookpulse-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hookpulse/lifecycle/hookpulse-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hookpulse-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hookpulse/conventions/hookpulse-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hookpulse-conventions.yml
- group: design
  href: https://artifacts.apis.io/hookpulse/asyncapi/hookpulse-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hookpulse-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/hookpulse/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/hookpulse/plans/hookpulse-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hookpulse-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hookpulse/rate-limits/hookpulse-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hookpulse-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/hookpulse/data-model/hookpulse-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hookpulse-data-model.yml
- group: docs
  title: ''
  type: APIReference
  url: https://hookpulse.net/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://hookpulse.net/api/billing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hookpulse.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hookpulse.net/privacy
- group: commercial
  href: https://artifacts.apis.io/hookpulse/terms/hookpulse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hookpulse-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hookpulse/privacy/hookpulse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hookpulse-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hookpulse/eligibility/hookpulse-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hookpulse-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hookpulse/ai-preferences/hookpulse-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hookpulse-ai-preferences.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://hookpulse.net/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://hookpulse.net/.well-known/skills/index.json
created: '2026-09-05'
description: HookPulse provides a dead‑man's‑switch monitoring service for scheduled tasks, webhooks, and automated workflows. Users configure monitors that periodically ping an ingest endpoint; if the expected pings cease, HookPulse records a miss and sends alerts. The platform targets AI agents and developers, offering a public REST API, a hosted MCP server, and agent‑readable documentation via llms.txt and OKF. It supports micropayments with x402/USDC for paid actions, and emphasizes monitoring of cron jobs, Stripe webhooks, n8n flows, and similar routines rather than traditional website uptime.
finops:
- has_sources: true
  method: derived
  name: HookPulse Finops
  primary_unit: extra endpoint
  service_category: ''
  slug: hookpulse-finops
  template: false
image: https://hookpulse.net/icon.svg
json_schemas:
- name: Billing
  property_count: 20
  slug: hookpulse-billing
- name: ChecagemAvulsa
  property_count: 9
  slug: hookpulse-checagem-avulsa
- name: Conta
  property_count: 2
  slug: hookpulse-conta
- name: Feed
  property_count: 6
  slug: hookpulse-feed
- name: FeedStatus
  property_count: 4
  slug: hookpulse-feed-status
- name: Metricas
  property_count: 9
  slug: hookpulse-metricas
- name: MonitorGithub
  property_count: 9
  slug: hookpulse-monitor-github
- name: Monitor
  property_count: 21
  slug: hookpulse-monitor
- name: Ok
  property_count: 1
  slug: hookpulse-ok
- name: PaymentQuota
  property_count: 7
  slug: hookpulse-payment-quota
- name: Ping
  property_count: 4
  slug: hookpulse-ping
- name: Templates
  property_count: 5
  slug: hookpulse-templates
- name: Trial
  property_count: 5
  slug: hookpulse-trial
jsonld:
- class_count: 22
  name: Hookpulse Context
  property_count: 127
  slug: hookpulse-context
layout: provider
mcp_servers:
- description: ''
  name: HookPulse MCP Server
  slug: mcp
modified: '2026-09-05'
name: HookPulse
nav: Providers
network: true
overview: 'HookPulse publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Apis.json API, Auth API, Billing API, and 31 more. Tagged areas include Monitoring, Observability, Cron, Webhook, and Heartbeat.


  The HookPulse catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  HookPulse''s developer surface includes changelog, documentation, authentication, API reference, pricing, and 40 more developer resources.'
plans:
- name: HookPulse Plans Pricing
  plan_count: 3
  slug: hookpulse-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 2
  name: HookPulse Rate Limits
  slug: hookpulse-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: HookPulse API Rules
  rule_count: 58
  severity_counts:
    error: 43
    hint: 0
    info: 6
    warn: 9
  slug: hookpulse-rules
score:
  band: strong
  composite: 65.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 59.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.2
  coverage:
    artifact_dirs: 41
    catalog_earned: 80.8
    catalog_earned_first_party: 20.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 35.6
    contract_quality: 73.2
    developer_ergonomics: 39.0
    discoverability: 73.3
    operational_transparency: 59.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 65.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 41.2
      total: 34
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
    score: 38.9
screenshot: https://apis.io/screenshots/hookpulse/hookpulse-2026-10-11T105413.png
security:
- kind: authentication
  name: HookPulse Authentication
  slug: hookpulse-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: HookPulse Domain Security
  slug: hookpulse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: HookPulse Vulnerability Disclosure
  slug: hookpulse-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: monitor-a-cron-job-with-a-dead-man-switch
  slug: hookpulse-monitor-a-cron-job
  url: https://artifacts.apis.io/hookpulse/skills/hookpulse-monitor-a-cron-job.md
- name: pay-for-actions-with-x402
  slug: hookpulse-pay-with-x402
  url: https://artifacts.apis.io/hookpulse/skills/hookpulse-pay-with-x402.md
- name: publish-a-public-status-feed
  slug: hookpulse-publish-status-feed
  url: https://artifacts.apis.io/hookpulse/skills/hookpulse-publish-status-feed.md
slug: hookpulse
tags:
- Monitoring
- Observability
- Cron
- Webhook
- Heartbeat
- Dead-mans-switch
- Alerting
- Status Pages
- Agent-Native
- MCP
- x402
- Micropayments
website: https://hookpulse.net
---
