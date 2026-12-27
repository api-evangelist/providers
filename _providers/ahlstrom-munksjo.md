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
- group: design
  href: https://artifacts.apis.io/ahlstrom-munksjo/conformance/ahlstrom-munksjo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ahlstrom-munksjo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ahlstrom-munksjo/llms/ahlstrom-munksjo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ahlstrom-munksjo-llms.txt
- group: other
  href: https://artifacts.apis.io/ahlstrom-munksjo/hosts/ahlstrom-munksjo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ahlstrom-munksjo-hosts.yml
- group: other
  href: https://artifacts.apis.io/ahlstrom-munksjo/vendors/ahlstrom-munksjo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ahlstrom-munksjo-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ahlstrom.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.ahlstrom.com/Media/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.ahlstrom.com/Media/releases/
- group: auth
  href: https://artifacts.apis.io/ahlstrom-munksjo/security/ahlstrom-munksjo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ahlstrom-munksjo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ahlstrom.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://ahlstrom.com
  reason: no-developer-program
  state: none
created: '2026-12-06'
description: Ahlstrom Munksjo, operating under the Ahlstrom brand, is a global leader in sustainable fiber solutions. The company designs, manufactures, and markets a wide range of innovative non‑woven and engineered materials for building, industrial, and consumer applications. Their mission is to expand the role of fiber‑based solutions for a sustainable everyday life, focusing on purity, protection, and environmental responsibility across diverse markets worldwide.
image: https://www.ahlstrom.com/link/55d2b3a9755c42cb85834975f50d5f87.aspx
layout: provider
modified: '2026-12-06'
name: Ahlstrom Munksjo
nav: Providers
network: true
overview: 'Ahlstrom Munksjo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Specialty Materials, Filter Media, Packaging Papers, Construction Materials, and Healthcare Materials.


  Ahlstrom Munksjo''s developer surface includes changelog and 8 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 12.1
      score: 9.4
      weight: 0.15
    base: 11.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.05
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 11.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ahlstrom Munksjo Domain Security
  slug: ahlstrom-munksjo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ahlstrom-munksjo
tags:
- Specialty Materials
- Filter Media
- Packaging Papers
- Construction Materials
- Healthcare Materials
- Automotive Materials
- Industrial Goods
website: https://ahlstrom.com
---
