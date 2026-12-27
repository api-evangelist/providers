---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/vwr/plans/vwr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vwr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vwr/rate-limits/vwr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vwr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vwr/finops/vwr-finops.yml
  title: ''
  type: FinOps
  url: finops/vwr-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.vwr.com/blog/
- group: auth
  href: https://artifacts.apis.io/vwr/security/vwr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vwr-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vwr
- group: company
  title: ''
  type: Website
  url: https://www.vwr.com
- group: start
  title: ''
  type: Portal
  url: https://us.vwr.com/store/
- group: other
  title: ''
  type: ParentCompany
  url: https://www.avantorsciences.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.vwr.com/store/content/externalContentPage.jsp?path=/content/en_US/ordering-purchasing/eProcurement.jsp
- group: design
  href: https://artifacts.apis.io/vwr/vocabulary/vwr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vwr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vwr/json-ld/vwr-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/vwr-context.jsonld
created: '2026-05-03'
description: VWR International, now part of Avantor, is a global distributor of laboratory supplies, chemicals, equipment, and services for the life sciences, pharmaceutical, biotechnology, and research industries. With over 180 years of history, VWR serves more than one million customers in over 30 countries. The company operates as Avantor's distribution and procurement platform, providing laboratory consumables, reagents, instruments, and cold chain solutions. VWR/Avantor offers e-procurement integrations and eProcurement APIs to support laboratory supply chain automation for enterprise customers through EDI, OCI/PunchOut, and catalog integration.
finops:
- has_sources: false
  method: generated
  name: VWR International (Avantor) Finops
  primary_unit: request
  service_category: API
  slug: vwr-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vwr.png
jsonld:
- class_count: 4
  name: Vwr Context
  property_count: 15
  slug: vwr-context
layout: provider
modified: '2026-10-06'
name: VWR International (Avantor)
nav: Providers
network: true
overview: 'VWR International (Avantor) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Distribution, Laboratory, Life Sciences, Procurement, and Scientific Supplies.


  The VWR International (Avantor) catalog on APIs.io includes 1 JSON-LD context.


  VWR International (Avantor)''s developer surface includes engineering blog, developer portal, and 10 more developer resources.'
plans:
- name: VWR International (Avantor) Plans Pricing
  plan_count: 3
  slug: vwr-plans-pricing
press:
- date: ''
  title: VWR Enters into Definitive Agreement with Avantor
  url: https://www.prnewswire.com/news-releases/vwr-enters-into-definitive-agreement-with-avantor-300452195.html
- date: ''
  title: Avantor to Acquire VWR for $6.4 Billion
  url: https://www.stblaw.com/about-us/news/view/2017/05/05/avantor-to-acquire-vwr-for-$6.4-billion
- date: ''
  title: Avantor Completes Acquisition of VWR
  url: https://www.biospace.com/avantor-completes-acquisition-of-vwr
- date: ''
  title: Avantor Services
  url: https://www.vwr.com/us/en/services
- date: ''
  title: Avantor® Completes Acquisition of VWR
  url: https://www.labmanager.com/avantor-completes-acquisition-of-vwr-5935
random_paper: 31
rate_limits:
- limit_count: 5
  name: VWR International (Avantor) Rate Limits
  slug: vwr-rate-limits
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 12.1
      score: 6.4
      weight: 0.15
    base: 14.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.3
  coverage:
    artifact_dirs: 11
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 12.7
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 7.1
  previous_composite: 13.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vwr/vwr-2026-06-20T201153.png
security:
- kind: domain-security
  name: VWR International (Avantor) Domain Security
  slug: vwr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vwr
tags:
- Distribution
- Laboratory
- Life Sciences
- Procurement
- Scientific Supplies
website: https://www.vwr.com
---
