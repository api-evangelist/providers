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
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://performline.com/company/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/performline/llms/performline-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/performline-llms.txt
- group: auth
  href: https://artifacts.apis.io/performline/well-known/performline-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/performline-support-security.txt
- group: agent
  href: https://artifacts.apis.io/performline/well-known/performline-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/performline-well-known.yml
- group: other
  href: https://artifacts.apis.io/performline/hosts/performline-hosts.yml
  title: ''
  type: Hosts
  url: hosts/performline-hosts.yml
- group: other
  href: https://artifacts.apis.io/performline/vendors/performline-vendors.yml
  title: ''
  type: Vendors
  url: vendors/performline-vendors.yml
- group: build
  href: https://artifacts.apis.io/performline/packages/performline-packages.yml
  title: ''
  type: SDKs
  url: packages/performline-packages.yml
- group: build
  href: https://artifacts.apis.io/performline/packages/performline-packages.yml
  title: ''
  type: Packages
  url: packages/performline-packages.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://lp.performline.com/pricing
- group: auth
  href: https://artifacts.apis.io/performline/security/performline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/performline-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://performline.com
- group: start
  title: ''
  type: GettingStarted
  url: https://performline.com/why-performline
- group: operate
  title: ''
  type: Support
  url: https://performline.com/contact
- group: company
  title: ''
  type: Blog
  url: https://performline.com/blog
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/PerformLine
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/performline-inc/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@performlineinc
coverage:
  checked: '2026-12-18'
  detail: PerformLine provides developer portal links but no public machine‑readable API specification was found.
  evidence:
  - status: 200
    url: https://performline.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: PerformLine provides AI‑powered marketing compliance software for banks and financial institutions. Its platform monitors omni‑channel marketing, pre‑publication, AI‑generated content, web, social, email, call and message interactions to ensure regulatory compliance. The solution includes rulebooks, workflow automation, integrations with business intelligence tools, and a compliance community. PerformLine helps organizations reduce risk, meet industry regulations, and maintain brand integrity across all consumer touchpoints.
image: https://performline.com/wp-content/uploads/2024/03/PerformLine-logo-on-white.png
layout: provider
modified: '2026-12-18'
name: Performline
nav: Providers
network: true
overview: 'Performline is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Marketing, Compliance, Artificial Intelligence, Fintech, and Banking.


  Performline''s developer surface includes pricing, getting-started guide, support, engineering blog, YouTube channel, and 12 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.62
      facet: regulatory
      mean: 20.4
      score: 9.6
      weight: 0.15
    base: 16.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.75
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
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Performline Domain Security
  slug: performline-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: performline
tags:
- Marketing
- Compliance
- Artificial Intelligence
- Fintech
- Banking
website: https://performline.com
---
