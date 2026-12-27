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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/betheshyft-com/llms/betheshyft-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/betheshyft-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/betheshyft-com/well-known/betheshyft-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/betheshyft-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/betheshyft-com/hosts/betheshyft-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/betheshyft-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.betheshyft.com/terms-condition/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.betheshyft.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/betheshyft-com/security/betheshyft-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/betheshyft-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://betheshyft.com/
- group: commercial
  href: https://artifacts.apis.io/betheshyft-com/terms/betheshyft-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/betheshyft-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/betheshyft-com/privacy/betheshyft-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/betheshyft-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/betheshyft-com/eligibility/betheshyft-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/betheshyft-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/betheshyft-com/data-license/betheshyft-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/betheshyft-com-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://betheshyft.com/
  reason: no-developer-program
  state: none
created: '2026-10-24'
description: Shyft sells nutrition supplements—including plant protein isolate, electrolytes, and fermented yeast protein—directly to athletes and health‑conscious consumers in India. The company also offers online nutrition consultations that can be accessed globally. Its products emphasize minimal, all‑natural ingredients, third‑party testing, and transparency.
image: https://d1mxd7n691o8sz.cloudfront.net/static/mindhouse/imagerepo/2026-04/logo-c305d1c2dc6e4a9cb2d7767c4d9c213b.png
layout: provider
modified: '2026-10-24'
name: Shyft
nav: Providers
network: true
overview: Shyft is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Nutrition Supplements, Plant Protein, Electrolytes, Fermented Yeast Protein, and Online Nutrition Consultation.
random_paper: 2
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.51
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/betheshyft-com/betheshyft-com-2026-11-03T121700.png
security:
- kind: domain-security
  name: Shyft Domain Security
  slug: betheshyft-com-domain-security
  summary_line: TLSv1.2 · DMARC
slug: betheshyft-com
tags:
- Nutrition Supplements
- Plant Protein
- Electrolytes
- Fermented Yeast Protein
- Online Nutrition Consultation
- Athlete Nutrition
website: https://betheshyft.com/
---
