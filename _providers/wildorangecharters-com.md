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
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: true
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
  score: 9.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Wild Orange Charters Agentic Access
  operation_count: 4
  slug: wildorangecharters-com-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- description: Public API providing site info and search capabilities.
  name: Wild Orange Charters Public Discovery API
  slug: wild-orange-charters-public-discovery-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/wildorangecharters-com/agentic-access/wildorangecharters-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wildorangecharters-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/wildorangecharters-com/rules/wildorangecharters-com-rules.yml
  title: ''
  type: Spectral
  url: rules/wildorangecharters-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/wildorangecharters-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wildorangecharters-com/conformance/wildorangecharters-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wildorangecharters-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wildorangecharters-com/llms/wildorangecharters-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wildorangecharters-com-llms.txt
- group: other
  href: https://artifacts.apis.io/wildorangecharters-com/a2a/wildorangecharters-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/wildorangecharters-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/wildorangecharters-com/well-known/wildorangecharters-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wildorangecharters-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/wildorangecharters-com/hosts/wildorangecharters-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wildorangecharters-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wildorangecharters-com/vendors/wildorangecharters-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wildorangecharters-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.google.com/
- group: auth
  href: https://artifacts.apis.io/wildorangecharters-com/security/wildorangecharters-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wildorangecharters-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wildorangecharters.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://wildorangecharters.com/rates-and-booking
- group: other
  title: ''
  type: Booking
  url: https://wildorangecharters.com/book
- group: company
  title: ''
  type: About
  url: https://wildorangecharters.com/the-boat
- group: company
  title: ''
  type: About
  url: https://wildorangecharters.com/captain-and-crew
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
created: '2026-11-28'
description: Wild Orange Charters is a family‑owned deep‑sea fishing charter based in Orange Beach, Alabama. Since 1995 the USCG‑licensed captain and crew provide private, six‑passenger trips on the Gulf of Mexico, offering half‑day, full‑day and extended outings. The service caters to families and anglers of all ages, featuring premium Shimano tackle, onboard cabin amenities, and flexible custom itineraries that adapt to seasonal fish species such as red snapper, grouper, amberjack and king mackerel. Guests can book online or via phone, with transparent pricing and no hidden fees.
image: https://wildorangecharters.com/assets/gallery/wo-010.jpg
layout: provider
modified: '2026-11-28'
name: Wild Orange Charters
nav: Providers
network: true
overview: 'Wild Orange Charters is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fishing, Charter, Family, Gulf, and Alabama.


  The Wild Orange Charters catalog on APIs.io includes 1 Spectral governance ruleset.


  Wild Orange Charters'' developer surface includes documentation, getting-started guide, and 15 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Wild Orange Charters API Rules
  rule_count: 24
  severity_counts:
    error: 22
    hint: 0
    info: 1
    warn: 1
  slug: wildorangecharters-com-rules
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 16.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.97
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.2
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.0
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wild Orange Charters Domain Security
  slug: wildorangecharters-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: get-site-info
  slug: wildorangecharters-com-getsiteinfo
  url: https://artifacts.apis.io/wildorangecharters-com/skills/wildorangecharters-com-getsiteinfo.md
slug: wildorangecharters-com
tags:
- Fishing
- Charter
- Family
- Gulf
- Alabama
website: https://wildorangecharters.com/
---
