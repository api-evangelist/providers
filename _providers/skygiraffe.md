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
  href: https://artifacts.apis.io/skygiraffe/security/skygiraffe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skygiraffe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skygiraffe.com
- group: other
  title: ''
  type: Acquisition
  url: https://www.servicenow.com/company/media/press-room/servicenow-acquires-skygiraffe.html
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/skygiraffe
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/skygiraffe
created: '2026-07-17'
description: SkyGiraffe was an enterprise-grade mobility platform that let companies build customized, job-specific mobile apps with no coding, connecting mobile workforces to corporate systems of record such as SAP, Oracle, Salesforce and ServiceNow. In 2016 the company added developer access, exposing a single secure endpoint for third-party apps to read from and write to those backend enterprise systems through the SkyGiraffe platform. Backed by 500 Startups (now 500 Global), Microsoft Ventures, and Trilogy Equity Partners across ~$10.5M in funding, SkyGiraffe was acquired by ServiceNow on October 25, 2017 and its technology and team were absorbed into ServiceNow's Now Platform mobile capabilities. The independent skygiraffe.com domain no longer hosts a product, developer portal, or API — it 301-redirects to ServiceNow's acquisition announcement — so there is no live, independent API surface to enrich.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/skygiraffe.png
layout: provider
modified: '2026-07-21'
name: SkyGiraffe
nav: Providers
network: true
overview: SkyGiraffe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Acquired, Enterprise Mobility, Mobile App Platform, and No-Code.
random_paper: 27
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.05
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/skygiraffe/skygiraffe-2026-09-02T155806.png
security:
- kind: domain-security
  name: SkyGiraffe Domain Security
  slug: skygiraffe-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: skygiraffe
tags:
- Company
- Acquired
- Enterprise Mobility
- Mobile App Platform
- No-Code
- Enterprise Integration
- ServiceNow
website: https://skygiraffe.com
---
