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
    consent_identity: signal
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documented at Astraea guides covering data management and platform features.
  name: Astraea Clinical Data Management API
  slug: astraea-clinical-data-management-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.tryastraea.com/security
- group: design
  href: https://artifacts.apis.io/astraea/conformance/astraea-conformance.yml
  title: ''
  type: Conformance
  url: conformance/astraea-conformance.yml
- group: other
  href: https://artifacts.apis.io/astraea/hosts/astraea-hosts.yml
  title: ''
  type: Hosts
  url: hosts/astraea-hosts.yml
- group: build
  href: https://artifacts.apis.io/astraea/integrations/astraea-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/astraea-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/astraea/vendors/astraea-vendors.yml
  title: ''
  type: Vendors
  url: vendors/astraea-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.tryastraea.com/security
- group: auth
  href: https://artifacts.apis.io/astraea/security/astraea-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/astraea-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.tryastraea.com/
- group: operate
  title: ''
  type: Support
  url: https://www.tryastraea.com/contact
- group: auth
  href: https://artifacts.apis.io/astraea/security/astraea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/astraea-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/astraea/llms/astraea-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/astraea-llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://www.tryastraea.com/guides
- group: docs
  title: ''
  type: APIReference
  url: https://www.tryastraea.com/platform/data-management
- group: start
  title: ''
  type: GettingStarted
  url: https://www.tryastraea.com/book-a-demo
- group: company
  title: ''
  type: Blog
  url: https://www.tryastraea.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tryastraea.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tryastraea.com/terms
coverage:
  checked: '2026-12-12'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://www.tryastraea.com/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: 'Astraea is a Y Combinator-backed (Spring 2026) clinical trial automation platform that gives pharmaceutical sponsors, biotechs, and CROs an AI operating system for clinical development. Founded by Joshua Wang and Sanmay Sarada, the platform orchestrates specialized AI agents across the full biometrics lifecycle - standards mapping, data normalization, CDISC mapping, SDTM and ADaM dataset generation, TFLs/TLFs, SAP, eCRFs, Define-XML, QC, and submission documents - turning a protocol and raw study data into FDA-submission-ready output. Astraea is positioned as sponsor-run software rather than a CRO: it runs inside the customer''s own secure environment so clinical data never reaches Astraea''s servers, with 21 CFR Part 11 compliance and audit-ready, standards-native traceability. The company reports serving 10+ global pharma and biotech sponsors with 30-50% faster reporting cycles.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/astraea.png
layout: provider
modified: '2026-07-18'
name: Astraea
nav: Providers
network: true
overview: 'Astraea is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Clinical Trials, Healthcare, Life Sciences, and Artificial Intelligence.


  Astraea''s developer surface includes support, documentation, API reference, getting-started guide, engineering blog, and 12 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 12.1
      score: 18.5
      weight: 0.15
    base: 22.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.75
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 23.7
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/astraea/astraea-2026-07-25T201457.png
security:
- kind: domain-security
  name: Astraea Domain Security
  slug: astraea-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Astraea Trust Center
  slug: astraea-trust-center
  summary_line: SOC 2, HIPAA
slug: astraea
tags:
- Company
- Clinical Trials
- Healthcare
- Life Sciences
- Artificial Intelligence
- Biometrics
- Clinical Development
- Pharmaceuticals
- CDISC
- Regulatory
website: https://www.tryastraea.com/
---
