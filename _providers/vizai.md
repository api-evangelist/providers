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
  url: https://www.viz.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.viz.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.viz.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.viz.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/vizai/security/vizai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vizai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vizai/security/vizai-trust-center.yml
  title: ''
  type: Compliance
  url: security/vizai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vizai/security/vizai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vizai-domain-security.yml
- group: other
  href: https://artifacts.apis.io/vizai/privacy/vizai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vizai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vizai/compliance/vizai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/vizai-compliance.yml
created: '2026-07-17'
description: Viz.ai is a healthcare AI company that builds an intelligent care coordination platform. Its FDA-cleared, AI-powered software analyzes medical imaging (CT, CTA, MRI, echocardiography) to detect suspected disease — stroke (large vessel occlusion, ICH), aneurysm, pulmonary embolism, and cardiovascular conditions — and automatically alerts and connects the multidisciplinary care team in real time to accelerate diagnosis and treatment. Backed by CRV, GV, Insight Partners, Scale Venture Partners, Seedcamp, Susa Ventures, and Threshold Ventures. Viz.ai exposes no public developer API; integration is delivered through clinical/enterprise deployment, and its governance-relevant public surface is a Drata-hosted Trust Center documenting a broad security and compliance program (SOC 2 Type II, HIPAA, and an extensive ISO family including ISO 42001 for AI management).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vizai.png
layout: provider
modified: '2026-07-21'
name: Viz.ai
nav: Providers
network: true
overview: 'Viz.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Medical Imaging, and Care Coordination.


  Viz.ai''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 12.1
      score: 8.9
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.7
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vizai/vizai-2026-09-02T170144.png
security:
- kind: domain-security
  name: Viz.ai Domain Security
  slug: vizai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Viz.ai Trust Center
  slug: vizai-trust-center
  summary_line: SOC 2 Type II, HIPAA, ISO/IEC 27001, ISO/IEC 27701, ISO 27799, ISO/IEC 27017, ISO/IEC 27018, ISO 22301, ISO/IEC 27035, ISO/IEC 42001, GDPR
slug: vizai
tags:
- Company
- Healthcare
- Artificial Intelligence
- Medical Imaging
- Care Coordination
- Clinical
- Diagnostics
- Stroke
website: https://www.viz.ai/
---
