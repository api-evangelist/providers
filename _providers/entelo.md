---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.entelo.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.rival-hr.com/entelo-recruit — a different registrable domain (entelo.com -> rival-hr.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  type: Website
  url: https://www.entelo.com
- group: other
  title: ''
  type: Product
  url: https://rival-hr.com/entelo-recruit/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rival-hr.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://rival-hr.com/resources/release-notes
- group: build
  title: ''
  type: Integrations
  url: https://rival-hr.com/integrations
- group: auth
  title: ''
  type: TrustCenter
  url: https://rival-hr.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://rival-hr.com/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rival-hr.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rival-hr.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/entelo/security/entelo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entelo-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/entelo/llms/entelo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/entelo-llms.txt
created: '2026-07-17'
description: Entelo is an AI-powered talent-sourcing and recruiting-automation platform for finding, engaging, and hiring candidates using predictive analytics, diversity-aware search, and candidate-engagement tooling. Entelo was acquired and is now delivered as "Entelo Recruit" within Rival (rival-hr.com), an AI-powered HR orchestration suite spanning recruiting, workflow, learning, and performance. Its former domain entelo.com now 301-redirects to Rival. No public developer portal, API reference, or OpenAPI is currently published for the Entelo/Rival Recruit product.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/entelo.png
layout: provider
modified: '2026-07-19'
name: Entelo
nav: Providers
network: true
overview: 'Entelo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Talent Acquisition, Human Resources, and Sourcing.


  Entelo''s developer surface includes changelog and 10 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 18.8
      score: 14.3
      weight: 0.15
    base: 15.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.54
  coverage:
    artifact_dirs: 5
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
    operational_transparency: 28.6
  previous_composite: 14.5
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/entelo/entelo-2026-07-25T213424.png
security:
- kind: domain-security
  name: Entelo Domain Security
  slug: entelo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Entelo Trust Center
  slug: entelo-trust-center
  summary_line: SOC 2, GDPR, ISO 27000 family, NIST, CIS Top 20, EU-U.S. Data Privacy Framework, Swiss-U.S. Data Privacy Framework, UK Extension to the EU-U.S. Data Privacy Framework
slug: entelo
tags:
- Company
- Recruiting
- Talent Acquisition
- Human Resources
- Sourcing
- Candidate Engagement
- Artificial Intelligence
- Applicant Tracking
website: https://www.entelo.com
---
