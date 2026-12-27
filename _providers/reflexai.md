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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/reflexai/llms/reflexai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reflexai-llms.txt
- group: other
  href: https://artifacts.apis.io/reflexai/hosts/reflexai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/reflexai-hosts.yml
- group: other
  href: https://artifacts.apis.io/reflexai/vendors/reflexai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/reflexai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reflexai.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://support.reflexai.com/_hcms/mem/saml?redirect_url=https%3A%2F%2Fsupport.reflexai.com%2F
- group: operate
  title: ''
  type: StatusPage
  url: https://status.reflexai.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reflexai.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.reflexai.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.reflexai.com/insights/press
- group: company
  title: ''
  type: Blog
  url: https://www.reflexai.com/insights/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ReflexAI
- group: auth
  href: https://artifacts.apis.io/reflexai/security/reflexai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reflexai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.reflexai.com/
coverage:
  checked: '2026-12-20'
  detail: The main site returns a JavaScript shell and no machine‑readable API spec was found.
  evidence:
  - status: 200
    url: https://www.reflexai.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-20'
description: ReflexAI provides AI‑powered contact‑center simulations, role‑play scenarios, and automated quality‑assurance tools that help teams train, perform, and improve in critical customer‑interaction moments. The platform enables realistic conversational training, performance analytics, and continuous improvement for support agents and AI assistants.
image: https://cdn.sanity.io/images/fm6j9w4b/production/886c6d493b147d62190057a76e3f777759e68ec0-1800x945.jpg?rect=0,3,1800,941&w=1200&h=627&fm=png&fit=crop
layout: provider
modified: '2026-12-20'
name: ReflexAI
nav: Providers
network: true
overview: 'ReflexAI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Contact Center, AI Simulation, Quality Assurance, Agent Training, and Healthcare.


  ReflexAI''s developer surface includes support, pricing, engineering blog, and 10 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 14.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.31
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ReflexAI Domain Security
  slug: reflexai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: reflexai
tags:
- Contact Center
- AI Simulation
- Quality Assurance
- Agent Training
- Healthcare
- Financial Services
- Crisis Response
website: https://www.reflexai.com/
---
