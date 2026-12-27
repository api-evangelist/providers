---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- group: other
  href: https://artifacts.apis.io/offstream/hosts/offstream-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/offstream-hosts.yml
- group: build
  href: https://artifacts.apis.io/offstream/integrations/offstream-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/offstream-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/offstream/vendors/offstream-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/offstream-vendors.yml
- group: auth
  href: https://artifacts.apis.io/offstream/security/offstream-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/offstream-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.useoffstream.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.useoffstream.com/guides
- group: company
  title: ''
  type: Blog
  url: https://www.useoffstream.com/resources
- group: operate
  title: ''
  type: Support
  url: https://www.useoffstream.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.useoffstream.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.useoffstream.com/terms-and-conditions
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.useoffstream.com/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: Offstream is a managed carbon MRV and certification service whose Webflow site (useoffstream.com) offers only services pages, guides and a contact form; it consumes carbon-registry APIs (Isometric live) but publishes no API, docs host, spec or llms.txt of its own.
  evidence:
  - status: 200
    url: https://www.useoffstream.com/
  - status: 200
    url: https://www.useoffstream.com/resources/carbon-registry-api-integrations
  - status: 404
    url: https://www.useoffstream.com/llms.txt
  - status: 404
    url: https://www.useoffstream.com/pricing
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Offstream is a Y Combinator-backed managed carbon compliance company for carbon removal project developers (biochar, BiCRS and BECCS). It provides managed MRV, managed credit certification, rapid LCA reports, biomass feedstock eligibility evaluations and financing readiness packages, and connects its dMRV platform to carbon registries such as Isometric through the registries' own APIs. Offstream does not publish a public developer API of its own.
image: https://cdn.prod.website-files.com/6acc336e0178e1acae0f962d/6b17adc1974e82b1ebcdfdd4_offstream-open-graph.png
layout: provider
modified: '2026-12-23'
name: Offstream
nav: Providers
network: true
overview: 'Offstream is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Carbon Credits, Carbon Removal, MRV, and Climate Tech.


  Offstream''s developer surface includes documentation, engineering blog, support, and 8 more developer resources.'
plans:
- name: Offstream Plans Pricing
  plan_count: 0
  slug: offstream-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 11.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.21
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Offstream Domain Security
  slug: offstream-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: offstream
tags:
- Company
- Carbon Credits
- Carbon Removal
- MRV
- Climate Tech
- Biochar
- Sustainability
website: https://www.useoffstream.com/
---
