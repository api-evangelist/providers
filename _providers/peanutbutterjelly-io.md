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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: PeanutButterJelly Agentic Access
  operation_count: 5
  slug: peanutbutterjelly-io-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://www.peanutbutterjelly.io/api
  baseurl_source: declared
  description: The Check Site API from PeanutButterJelly — 1 operation(s) for check site.
  name: PeanutButterJelly Check Site API
  slug: peanutbutterjelly-io-check-site-api
- baseURL: https://www.peanutbutterjelly.io/api
  baseurl_source: declared
  description: The Compare API from PeanutButterJelly — 1 operation(s) for compare.
  name: PeanutButterJelly Compare API
  slug: peanutbutterjelly-io-compare-api
- baseURL: https://www.peanutbutterjelly.io/api
  baseurl_source: declared
  description: The Deal API from PeanutButterJelly — 1 operation(s) for deal.
  name: PeanutButterJelly Deal API
  slug: peanutbutterjelly-io-deal-api
- baseURL: https://www.peanutbutterjelly.io/api
  baseurl_source: declared
  description: The Guide API from PeanutButterJelly — 1 operation(s) for guide.
  name: PeanutButterJelly Guide API
  slug: peanutbutterjelly-io-guide-api
- baseURL: https://www.peanutbutterjelly.io/api
  baseurl_source: declared
  description: The Search API from PeanutButterJelly — 1 operation(s) for search.
  name: PeanutButterJelly Search API
  slug: peanutbutterjelly-io-search-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/peanutbutterjelly-io/agentic-access/peanutbutterjelly-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/peanutbutterjelly-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/peanutbutterjelly-io/rules/peanutbutterjelly-io-rules.yml
  title: ''
  type: Spectral
  url: rules/peanutbutterjelly-io-rules.yml
- group: design
  href: https://artifacts.apis.io/peanutbutterjelly-io/errors/peanutbutterjelly-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/peanutbutterjelly-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/peanutbutterjelly-io/conformance/peanutbutterjelly-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/peanutbutterjelly-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/peanutbutterjelly-io/llms/peanutbutterjelly-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peanutbutterjelly-io-llms.txt
- group: other
  href: https://artifacts.apis.io/peanutbutterjelly-io/hosts/peanutbutterjelly-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/peanutbutterjelly-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/peanutbutterjelly-io/vendors/peanutbutterjelly-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/peanutbutterjelly-io-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.peanutbutterjelly.io/blog
- group: auth
  href: https://artifacts.apis.io/peanutbutterjelly-io/security/peanutbutterjelly-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peanutbutterjelly-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://peanutbutterjelly.io/
created: '2026-11-20'
description: PeanutButterJelly is a purpose‑driven digital marketplace that funds student scholarships and 501(c)(3) hunger‑relief programs through affiliate commerce commissions. Operating on the Solana blockchain, its PJELLY token powers transparent allocation of funds across 40+ partner retailers, supporting education and food security initiatives through 2028. The platform combines tokenomics, a whitepaper, and community‑run programs to create sustainable impact while offering a marketplace for merchants and consumers.
image: https://www.peanutbutterjelly.io/og-image.png
layout: provider
modified: '2026-11-20'
name: PeanutButterJelly
nav: Providers
network: true
overview: 'PeanutButterJelly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Check Site API, Compare API, Deal API, and 2 more. Tagged areas include Education, Finance, Blockchain, Marketplace, and Non-Profit.


  The PeanutButterJelly catalog on APIs.io includes 1 Spectral governance ruleset.


  PeanutButterJelly''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: PeanutButterJelly API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: peanutbutterjelly-io-rules
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.72
      facet: regulatory
      mean: 18.4
      score: 6.9
      weight: 0.15
    base: 22.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.91
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 50.7
    developer_ergonomics: 2.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: PeanutButterJelly Domain Security
  slug: peanutbutterjelly-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: peanutbutterjelly-io
tags:
- Education
- Finance
- Blockchain
- Marketplace
- Non-Profit
website: https://peanutbutterjelly.io/
---
