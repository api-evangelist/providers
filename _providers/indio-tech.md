---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/indio-tech/security/indio-tech-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/indio-tech-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/indio-tech/security/indio-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/indio-tech-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/indio-technologies
- group: company
  title: ''
  type: Website
  url: https://www.useindio.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.useindio.com/en/
- group: other
  title: ''
  type: DeveloperProgram
  url: https://devcenter.myappliedproducts.com/home
- group: other
  title: ''
  type: ParentCompany
  url: https://www1.appliedsystems.com/en-us/solutions/for-agents/insurance-application-software/indio/
- group: commercial
  href: https://artifacts.apis.io/indio-tech/plans/indio-tech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/indio-tech-plans-pricing.yml
created: '2026-07-10'
description: Indio Technologies is a cloud-based insurance application and submissions platform for commercial insurance agencies and brokers, acquired by and now part of Applied Systems. Indio replaces manual PDF forms and spreadsheets with a library of 10,000+ digitally enhanced "smart" insurance forms and ACORD applications, a submission workspace that packages digital applications, schedule workbooks, document-upload requests and e-signature requests, plus secure document sharing. Indio does not publish a self-service public developer API. Programmatic access is partner/carrier-gated and delivered through Applied Systems - the Applied Epic bi-directional integration and SDK, the IVANS data exchange API (used to move submission and proposal data between agencies, brokers and carriers), and the Applied DevCenter partner developer program. The API surfaces below are modeled from Indio's documented product concepts (submissions, forms/applications, clients, documents and e-signatures); they
  are logical groupings, not publicly documented endpoints (endpointsModeled).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/indio-tech.png
layout: provider
modified: '2026-07-25'
name: Indio Technologies
nav: Providers
network: true
overview: 'Indio Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Insurtech, Insurance Applications, Submissions, and Digital Forms.


  Indio Technologies'' developer surface includes documentation and 7 more developer resources.'
plans:
- name: Indio Technologies Plans Pricing
  plan_count: 2
  slug: indio-tech-plans-pricing
random_paper: 36
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 16.6
      score: 13.0
      weight: 0.15
    base: 6.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.38
  coverage:
    artifact_dirs: 4
    catalog_earned: 29.0
    catalog_earned_first_party: 0.0
    catalog_gap: 86.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/indio-tech/indio-tech-2026-10-11T190100.png
security:
- kind: domain-security
  name: Indio Technologies Domain Security
  slug: indio-tech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Indio Technologies Vulnerability Disclosure
  slug: indio-tech-vulnerability-disclosure
  summary_line: Hackerone
slug: indio-tech
tags:
- Insurance
- Insurtech
- Insurance Applications
- Submissions
- Digital Forms
- ACORD
- E-Signature
- Commercial Insurance
- Applied Systems
- Partner API
website: https://www.useindio.com
---
