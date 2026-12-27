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
  href: https://artifacts.apis.io/auxilius/security/auxilius-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/auxilius-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.auxilius.co/
- group: company
  title: ''
  type: Blog
  url: https://www.auxilius.co/resources
- group: operate
  title: ''
  type: Support
  url: https://www.auxilius.co/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.auxilius.co/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.auxilius.co/
- group: design
  href: https://artifacts.apis.io/auxilius/conformance/auxilius-conformance.yml
  title: ''
  type: Conformance
  url: conformance/auxilius-conformance.yml
- group: other
  href: https://artifacts.apis.io/auxilius/privacy/auxilius-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/auxilius-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/auxilius/compliance/auxilius-compliance.yml
  title: ''
  type: Attestations
  url: compliance/auxilius-compliance.yml
created: '2026-07-17'
description: Auxilius is R&D finance automation software for biopharmaceutical companies, purpose-built to manage clinical trial finances. The platform automates clinical expense accruals and financial close with built-in audit controls, tracks investigator grant spend by mapping patient-visit data to site contracts, and models and re-forecasts study spend as trial conditions change. It integrates with clinical (Medrio, Veeva), financial (Oracle NetSuite, Workday, SAP, QuickBooks), procurement (Coupa, Bill.com), and planning (Planful, Anaplan) systems, delivering variance analysis, automated reconciliation, and audit-ready role-based approval workflows. Auxilius is SOC 1 Type 2 and SOC 2 Type 2 compliant and is used by 100+ biopharma companies. It is backed by Bain Capital Ventures. No public developer API is currently published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/auxilius.png
layout: provider
modified: '2026-07-18'
name: Auxilius
nav: Providers
network: true
overview: 'Auxilius is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Biopharma, Clinical Trials, and Finance.


  Auxilius'' developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.95
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/auxilius/auxilius-2026-07-25T201857.png
security:
- kind: domain-security
  name: Auxilius Domain Security
  slug: auxilius-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: auxilius
tags:
- Company
- Healthcare
- Biopharma
- Clinical Trials
- Finance
- Accounting
- FinOps
- Software-as-a-Service
website: https://www.auxilius.co/
---
