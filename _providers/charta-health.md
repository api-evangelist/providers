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
- group: company
  title: ''
  type: Website
  url: https://www.chartahealth.com/
- group: company
  title: ''
  type: About
  url: https://www.chartahealth.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.chartahealth.com/resources
- group: operate
  title: ''
  type: Support
  url: https://www.chartahealth.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://www.chartahealth.com/demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chartahealth.com/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/charta-health
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/charta-health/
- group: company
  title: ''
  type: Careers
  url: https://www.chartahealth.com/careers
- group: auth
  href: https://artifacts.apis.io/charta-health/security/charta-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/charta-health-domain-security.yml
- group: other
  href: https://artifacts.apis.io/charta-health/privacy/charta-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/charta-health-privacy-policy.yml
created: '2026-07-17'
description: Charta Health is a healthcare AI company (founded 2023) that provides AI-powered medical chart review and autonomous coding for provider groups, FQHCs, MSOs, health systems, and payers. Its platform streams charts in from hundreds of EHR, clearinghouse, and billing integrations, then audits every patient encounter pre-billing to generate codes, surface missed revenue and E/M leveling issues, identify HCC risk-adjustment codes with supporting documentation citations, reduce payer audit risk, and deliver data-driven provider feedback. Charta reports outcomes such as an 11% revenue uplift from scaling pre-billing review across 100% of encounters. Integrations are built per customer against the customer's EHR (e.g. athenahealth Marketplace); Charta does not publish a public self-serve developer API or portal.
image: https://cdn.prod.website-files.com/697bac58e9de4034f20cb7a7/6997b685aa4566ba36a160b9_Open%20Graph.png
layout: provider
modified: '2026-07-18'
name: Charta Health
nav: Providers
network: true
overview: 'Charta Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Medical Coding, and Revenue Cycle Management.


  Charta Health''s developer surface includes engineering blog, support, signup flow, and 8 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.88
      facet: regulatory
      mean: 12.1
      score: 6.2
      weight: 0.15
    base: 11.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.64
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/charta-health/charta-health-2026-07-25T205105.png
security:
- kind: domain-security
  name: Charta Health Domain Security
  slug: charta-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: charta-health
tags:
- Company
- Healthcare
- Artificial Intelligence
- Medical Coding
- Revenue Cycle Management
- Chart Review
- Clinical Documentation
- Risk Adjustment
- Autonomous Coding
- EHR Integration
- Payer Compliance
website: https://www.chartahealth.com/
---
