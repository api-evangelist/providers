---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/connectmyshop-app/lifecycle/connectmyshop-app-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/connectmyshop-app-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/connectmyshop-app/hosts/connectmyshop-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/connectmyshop-app-hosts.yml
- group: build
  href: https://artifacts.apis.io/connectmyshop-app/integrations/connectmyshop-app-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/connectmyshop-app-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/connectmyshop-app/vendors/connectmyshop-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/connectmyshop-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/connectmyshop-app/security/connectmyshop-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/connectmyshop-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://connectmyshop.app/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://connectmyshop.app/privacy
- group: other
  href: https://artifacts.apis.io/connectmyshop-app/privacy/connectmyshop-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/connectmyshop-app-privacy-policy.yml
coverage:
  checked: '2026-11-04'
  detail: ConnectMyShop's Etsy-to-AI-assistant MCP service has shut down; its former MCP endpoint https://connectmyshop.app/mcp now answers 410 with a JSON shutdown notice, /openapi.json, /llms.txt and /docs answer 410, api.connectmyshop.app does not resolve, and no published contract exists. Identity verified from the company site, whose title reads "ConnectMyShop has shut down". The /security, /data-deletion and /partners/terms pages linked from the privacy policy return 410 with the shutdown notice, so they were not recorded. No image published (only an inline SVG logo). The MCP Registry search for "connectmyshop" returned 0 servers on 2026-11-04.
  evidence:
  - status: 200
    url: https://connectmyshop.app/
  - status: 200
    url: https://connectmyshop.app/privacy
  - status: 410
    url: https://connectmyshop.app/security
  - status: 410
    url: https://connectmyshop.app/data-deletion
  - status: 410
    url: https://connectmyshop.app/partners/terms
  - status: 410
    url: https://connectmyshop.app/mcp
  - status: 410
    url: https://connectmyshop.app/openapi.json
  reason: defunct
  state: none
created: '2026-11-04'
description: 'ConnectMyShop (connectmyshop.app, styled "Connect My Shop") was a service that connected an Etsy seller''s shop, authorized through Etsy sign-in with OAuth scopes, to AI assistants the seller chose, letting those assistants read and change listings, inventory and other shop data on the seller''s behalf. As of November 2026 the company has shut down: its website states the service no longer reads or changes Etsy shops and that paid plans were cancelled and refunded. Only the shutdown notice and the privacy policy (last updated October 28, 2026) remain online; support remains reachable at support@connectmyshop.app.'
layout: provider
modified: '2026-11-04'
name: ConnectMyShop
nav: Providers
network: true
overview: ConnectMyShop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Etsy, E-Commerce, AI Assistant, and MCP.
plans:
- name: ConnectMyShop Plans Pricing
  plan_count: 0
  slug: connectmyshop-app-plans-pricing
random_paper: 24
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ConnectMyShop Domain Security
  slug: connectmyshop-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: connectmyshop-app
tags:
- Company
- Etsy
- E-Commerce
- AI Assistant
- MCP
- Shop Management
- Discontinued
website: https://connectmyshop.app/
---
