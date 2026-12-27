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
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.genomemedical.com/category/all/feed/
- group: company
  title: ''
  type: Website
  url: https://www.genomemedical.com
- group: operate
  title: ''
  type: Support
  url: https://www.genomemedical.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.genomemedical.com/category/all/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.genomemedical.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://portal.genomemedical.com/privacy
- group: start
  title: ''
  type: Login
  url: https://portal.genomemedical.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.genomemedical.com
- group: auth
  href: https://artifacts.apis.io/genome-medical/security/genome-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genome-medical-domain-security.yml
- group: other
  href: https://artifacts.apis.io/genome-medical/privacy/genome-medical-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/genome-medical-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/genome-medical/eligibility/genome-medical-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/genome-medical-eligibility.yml
created: '2026-07-17'
description: Genome Medical is a telehealth-enabled genetic services provider offering expert genetic counseling, test selection and ordering support, results interpretation, and clinical trial matching for individuals with rare and hereditary conditions. It partners with health systems, life sciences organizations, and genetic testing labs to scale genetic care, reduce diagnostic backlogs, and accelerate diagnoses through a proprietary clinical platform and patient portal. Genome Medical does not currently publish a public developer API; this profile captures its identity, security posture, and public web properties for the API Evangelist network.
image: https://www.genomemedical.com/wp-content/uploads/2023/03/Fbook.jpg
layout: provider
modified: '2026-10-06'
name: Genome Medical
nav: Providers
network: true
overview: 'Genome Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Genomics, Genetic Counseling, and Telehealth.


  Genome Medical''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 13.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.51
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/genome-medical/genome-medical-2026-07-25T215624.png
security:
- kind: domain-security
  name: Genome Medical Domain Security
  slug: genome-medical-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Genome Medical Trust Center
  slug: genome-medical-trust-center
  summary_line: trust center published
slug: genome-medical
tags:
- Company
- Healthcare
- Genomics
- Genetic Counseling
- Telehealth
- Precision Medicine
- Life Sciences
website: https://www.genomemedical.com
---
