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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/reletter-com/plans/reletter-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reletter-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/reletter-com/authentication/reletter-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reletter-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/reletter-com/llms/reletter-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reletter-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/reletter-com/well-known/reletter-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reletter-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/reletter-com/hosts/reletter-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reletter-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/reletter-com/vendors/reletter-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reletter-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reletter.com/legal/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.reletter.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reletter.com/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://reletter.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://reletter.com/charts/substack/news/free
- group: start
  title: ''
  type: Login
  url: https://reletter.com/login
- group: company
  title: ''
  type: Blog
  url: https://reletter.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://reletter.com/developers/mcp
- group: docs
  title: ''
  type: Documentation
  url: https://help.reletter.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.reletter.com
- group: docs
  title: ''
  type: APIReference
  url: https://reletter.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/reletter-com/security/reletter-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reletter-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reletter.com/
created: '2026-11-22'
description: Reletter provides a searchable database of over seven million newsletters across platforms like Substack, LinkedIn, Ghost, Beehiiv, and Kit. Users can discover newsletters by topic, access subscriber numbers, contacts, rankings, and full-text posts, and set up real‑time alerts. The platform offers API access for apps, agents, and outreach tools, enabling automated newsletter research, targeting, and data export for marketing, PR, and AI use cases.
image: https://reletter.com/sharer.png
layout: provider
modified: '2026-11-22'
name: Reletter
nav: Providers
network: true
overview: 'Reletter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Newsletters, Data, Marketing, and Artificial Intelligence.


  Reletter''s developer surface includes authentication, support, pricing, engineering blog, getting-started guide, documentation, API reference, and 12 more developer resources.'
plans:
- name: Reletter Plans Pricing
  plan_count: 3
  slug: reletter-com-plans-pricing
random_paper: 35
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 28.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.34
  coverage:
    artifact_dirs: 12
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Reletter Authentication
  slug: reletter-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Reletter Domain Security
  slug: reletter-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reletter-com
tags:
- Newsletters
- Data
- Marketing
- Artificial Intelligence
website: https://reletter.com/
---
