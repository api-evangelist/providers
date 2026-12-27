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
  type: Website
  url: https://www.radai.com/
- group: company
  title: ''
  type: Blog
  url: https://www.radai.com/blog
- group: auth
  title: ''
  type: Compliance
  url: https://www.radai.com/security
- group: auth
  href: https://artifacts.apis.io/radai/security/radai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/radai-trust-center.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iubenda.com/privacy-policy/49756136
- group: auth
  href: https://artifacts.apis.io/radai/security/radai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/radai-domain-security.yml
- group: other
  href: https://artifacts.apis.io/radai/privacy/radai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/radai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/radai/compliance/radai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/radai-compliance.yml
created: '2026-07-17'
description: 'Rad AI is a San Francisco based healthcare technology company that builds generative and machine-learning software for radiology. Its products help radiologists work faster and reduce burnout: Rad AI Reporting is a generative AI reporting platform, Rad AI Impressions automatically generates customized report impressions (reported to save radiologists 60+ minutes per shift), and Rad AI Continuity manages follow-up of incidental findings. The company is SOC 2 Type II and HIPAA certified and is backed by Khosla Ventures. Rad AI markets its clinical products directly to health systems and imaging groups and does not currently publish a public developer API, developer portal, or SDKs; this profile captures its identity, security posture, and compliance program for the API Evangelist network.'
image: https://cdn.prod.website-files.com/6152daa24c01cd3e8c46dd83/6178457e07836e87e97eef32_Rad%20AI%20Open%20Graph.jpg
layout: provider
modified: '2026-07-20'
name: Rad AI
nav: Providers
network: true
overview: 'Rad AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Radiology, Artificial Intelligence, and Medical Imaging.


  Rad AI''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 12.1
      score: 9.7
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.88
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/radai/radai-2026-09-02T152742.png
security:
- kind: domain-security
  name: Rad AI Domain Security
  slug: radai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Rad AI Trust Center
  slug: radai-trust-center
  summary_line: SOC 2 Type II, HIPAA
slug: radai
tags:
- Company
- Healthcare
- Radiology
- Artificial Intelligence
- Medical Imaging
- Clinical
website: https://www.radai.com/
---
