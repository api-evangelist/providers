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
- group: auth
  href: https://artifacts.apis.io/docutap/security/docutap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docutap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.docutap.com/
- group: start
  title: ''
  type: Login
  url: https://dtlogin.experityhealth.com
- group: operate
  title: ''
  type: Support
  url: https://www.experityhealth.com/support/
created: '2026-07-17'
description: DocuTAP was an urgent care EHR and practice-management software company based in Sioux Falls, South Dakota, backed by Bessemer Venture Partners. In 2019 DocuTAP merged with Practice Velocity to form Experity, the on-demand and urgent-care healthcare technology vendor. The DocuTAP EMR/PM product continues under the Experity portfolio, with customer sign-in at dtlogin.experityhealth.com; the legacy docutap.com domain is no longer actively maintained (its TLS certificate has expired). No public developer portal or API is currently published for DocuTAP.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/docutap.png
layout: provider
modified: '2026-07-18'
name: DocuTAP
nav: Providers
network: true
overview: 'DocuTAP is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Electronic Health Records, Urgent Care, and Practice Management.


  DocuTAP''s developer surface includes support and 3 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 7.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.34
  coverage:
    artifact_dirs: 2
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DocuTAP Domain Security
  slug: docutap-domain-security
  summary_line: DMARC
slug: docutap
tags:
- Company
- Healthcare
- Electronic Health Records
- Urgent Care
- Practice Management
- Health IT
- Experity
website: https://www.docutap.com/
---
