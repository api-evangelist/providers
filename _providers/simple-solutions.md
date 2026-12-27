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
- group: other
  href: https://artifacts.apis.io/simple-solutions/hosts/simple-solutions-hosts.yml
  title: ''
  type: Hosts
  url: hosts/simple-solutions-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://simplesolutions.org/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://simplesolutions.org/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/simple-solutions/security/simple-solutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simple-solutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://simplesolutions.org/
- group: company
  title: ''
  type: Blog
  url: https://simplesolutions.org/teaching-resources/blog/
coverage:
  checked: '2026-11-30'
  detail: Simple Solutions provides educational worksheets and does not offer a developer API.
  evidence:
  - status: 200
    url: https://simplesolutions.org/
  reason: not-a-software-company
  state: none
created: '2026-11-30'
description: Simple Solutions provides supplementary educational materials, including elementary school workbooks, interleaving and retrieval practice resources, aimed at helping students succeed. Their offerings include printable worksheets, activity guides, and digital tools designed to reinforce learning concepts through spaced repetition and active recall techniques. The company focuses on K-12 education, delivering content that supports teachers and parents in fostering effective study habits and improving academic outcomes.
image: https://simplesolutions.org/wp-content/uploads/2023/03/featured-banner1-1.png
layout: provider
modified: '2026-11-30'
name: Simple Solutions
nav: Providers
network: true
overview: 'Simple Solutions is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, K-12, Worksheets, Learning, and Supplementary Materials.


  Simple Solutions'' developer surface includes engineering blog and 5 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 18.4
      score: 10.7
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.53
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Simple Solutions Domain Security
  slug: simple-solutions-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: simple-solutions
tags:
- Education
- K-12
- Worksheets
- Learning
- Supplementary Materials
website: https://simplesolutions.org/
---
