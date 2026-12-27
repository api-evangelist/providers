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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/beijingaccbbiotechltd/hosts/beijingaccbbiotechltd-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beijingaccbbiotechltd-hosts.yml
- group: other
  href: https://artifacts.apis.io/beijingaccbbiotechltd/vendors/beijingaccbbiotechltd-vendors.yml
  title: ''
  type: Vendors
  url: vendors/beijingaccbbiotechltd-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://accbiotech.com/tc/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://accbiotech.com/tc/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://accbiotech.com/tc/blog
- group: auth
  href: https://artifacts.apis.io/beijingaccbbiotechltd/security/beijingaccbbiotechltd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beijingaccbbiotechltd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://accbiotech.com
- group: commercial
  href: https://artifacts.apis.io/beijingaccbbiotechltd/terms/beijingaccbbiotechltd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beijingaccbbiotechltd-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beijingaccbbiotechltd/privacy/beijingaccbbiotechltd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beijingaccbbiotechltd-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/beijingaccbbiotechltd/data-license/beijingaccbbiotechltd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/beijingaccbbiotechltd-data-license.yml
coverage:
  checked: '2026-09-27'
  detail: The company website provides no developer documentation or API reference.
  evidence:
  - status: 200
    url: https://accbiotech.com
  reason: no-developer-program
  state: none
created: '2026-09-27'
description: ACC Biotech Limited (北京雅康博生物科技有限公司) is a Hong‑Kong based professional health‑supplement OEM/ODM manufacturer. It offers end‑to‑end services from formulation design, global ingredient sourcing, production, packaging and regulatory compliance, serving clients worldwide. The company also provides patented ingredient development and a range of supplement dosage forms.
image: https://accbiotech.com/site/assets/images/og-image.png
layout: provider
modified: '2026-09-27'
name: Beijingaccbbiotechltd
nav: Providers
network: true
overview: 'Beijingaccbbiotechltd is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Health Supplements, OEM, and ODM.


  Beijingaccbbiotechltd''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 10.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.18
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/beijingaccbbiotechltd/beijingaccbbiotechltd-2026-10-11T101753.png
security:
- kind: domain-security
  name: Beijingaccbbiotechltd Domain Security
  slug: beijingaccbbiotechltd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: beijingaccbbiotechltd
tags:
- Company
- Biotechnology
- Health Supplements
- OEM
- ODM
- Hong Kong
website: https://accbiotech.com
---
