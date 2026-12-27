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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public REST API for MTG sealed product pricing data across UK retailers.
  name: Boostermage API
  slug: boostermage-api
- baseURL: https://api.boostermage.com
  baseurl_source: declared
  conformant_ops: 1
  description: Public REST API for MTG sealed product pricing data across UK retailers. Free and read-only. Listing links always point to Boostermage product pages; retailer and affiliate destination URLs are not ex
  name: Boostermage API API
  slug: boostermage-api-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/boostermage-com/rules/boostermage-com-rules.yml
  title: ''
  type: Spectral
  url: rules/boostermage-com-rules.yml
- group: design
  href: https://artifacts.apis.io/boostermage-com/conformance/boostermage-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/boostermage-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/boostermage-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/boostermage-com/well-known/boostermage-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/boostermage-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/boostermage-com/hosts/boostermage-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/boostermage-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/boostermage-com/vendors/boostermage-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/boostermage-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/boostermage-com/security/boostermage-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boostermage-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://boostermage.com/
- group: company
  title: ''
  type: About
  url: https://boostermage.com/about/
- group: commercial
  title: ''
  type: Privacy
  url: https://boostermage.com/privacy/
- group: other
  href: https://artifacts.apis.io/boostermage-com/privacy/boostermage-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/boostermage-com-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://boostermage.com/.well-known/agent-skills/index.json
created: '2026-11-02'
description: 'Boostermage provides an independent price comparison service for Magic: The Gathering sealed products across UK retailers. It tracks booster boxes, packs, bundles, decks and other sealed releases, offering market information and price alerts. The site is not affiliated with Wizards of the Coast and aims to help collectors find the best deals.'
layout: provider
modified: '2026-11-02'
name: Boostermage
nav: Providers
network: true
overview: 'Boostermage publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Company, Price Comparison, Magic The Gathering, UK Retail, and Collectibles.


  The Boostermage catalog on APIs.io includes 1 Spectral governance ruleset.


  Boostermage''s developer surface includes privacy policy and 11 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Boostermage API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: boostermage-com-rules
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 22.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.14
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 38.0
    developer_ergonomics: 6.3
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 23.1
  provenance:
    conformance: derived
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Boostermage Domain Security
  slug: boostermage-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: search-products
  slug: boostermage-com-search_products
  url: https://artifacts.apis.io/boostermage-com/skills/boostermage-com-search_products.md
slug: boostermage-com
tags:
- Company
- Price Comparison
- Magic The Gathering
- UK Retail
- Collectibles
website: https://boostermage.com/
---
