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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/cudl/llms/cudl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cudl-llms.txt
- group: agent
  href: https://artifacts.apis.io/cudl/well-known/cudl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cudl-well-known.yml
- group: other
  href: https://artifacts.apis.io/cudl/hosts/cudl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cudl-hosts.yml
- group: other
  href: https://artifacts.apis.io/cudl/vendors/cudl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cudl-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://origence.com/resources/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://origence.com/cudl/dealers/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.origence.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://origence.com/resources/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://origence.com/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://origence.com/leadership/
- group: company
  title: ''
  type: Blog
  url: https://origence.com/blog/
- group: start
  href: https://artifacts.apis.io/cudl/quick-start
  title: ''
  type: GettingStarted
  url: /quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://developer.origence.com/
- group: auth
  href: https://artifacts.apis.io/cudl/security/cudl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cudl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cudl.com/
coverage:
  checked: '2026-11-16'
  detail: Developer portal redirects to a login page rendered as JavaScript with no public API documentation.
  evidence:
  - status: 200
    url: https://dealer.cudl.com
  reason: partner-login
  state: gated
created: '2026-11-16'
description: CUDL (Credit Union Direct Lending) is a technology platform that connects credit unions with automobile dealers to streamline auto financing. Operating under the Origence brand, CUDL provides a real‑time lending network, digital contract automation, and loan decisioning tools that serve over 1,100 credit unions and 20,000 dealerships across the United States. The platform offers integrated solutions for credit unions and dealers, including credit applications, lender network access, digital contracting, and AI‑driven underwriting, aiming to accelerate loan processing and improve dealer‑lender relationships.
image: https://origence.com/wp-content/uploads/2025/11/cudl-home-hero-scaled.jpg
layout: provider
modified: '2026-11-16'
name: CUDL
nav: Providers
network: true
overview: 'CUDL is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Auto Finance, Lending, and Credit Union.


  CUDL''s developer surface includes support, engineering blog, getting-started guide, documentation, and 11 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 20.4
      score: 14.1
      weight: 0.15
    base: 16.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.78
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 58.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CUDL Domain Security
  slug: cudl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cudl
tags:
- Company
- Fintech
- Auto Finance
- Lending
- Credit Union
website: https://cudl.com/
---
