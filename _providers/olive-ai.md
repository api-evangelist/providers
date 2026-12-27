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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/olive-ai/security/olive-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/olive-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/olive-ai/security/olive-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/olive-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/olive-ai/security/olive-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/olive-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oliveai.com
- group: other
  title: ''
  type: Acquirer-Waystar
  url: https://www.waystar.com
- group: other
  title: ''
  type: Acquirer-HumataHealth
  url: https://www.humatahealth.com
- group: company
  title: ''
  type: News-WindDown
  url: https://www.fiercehealthcare.com/health-tech/once-high-flying-unicorn-olive-ai-sells-two-key-businesses-winds-down-operations
- group: company
  title: ''
  type: News-AssetSale
  url: https://www.modernhealthcare.com/mergers-acquisitions/olive-ai-sells-waystar-humata-health/
- group: company
  title: ''
  type: News-Shutdown
  url: https://www.healthcaredive.com/news/olive-ai-shuts-down/698455/
- group: other
  title: ''
  type: AdvisorAnnouncement
  url: https://www.lincolninternational.com/transactions/olive-ai-has-sold-substantially-all-of-its-assets-to-waystar-and-humata-health/
- group: other
  title: ''
  type: StartupObituary
  url: https://startupobituary.com/p/olive
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/oliveai/
created: '2026-05-25'
description: Olive AI was a Columbus, Ohio healthcare automation company founded in 2012 by Sean Lane (originally as CrossChx, rebranded to Olive in 2017). The company built robotic process automation (RPA), AI, and workflow tooling aimed at the healthcare revenue cycle — including a "digital workforce" marketed as "Olive" that automated repetitive administrative tasks in hospitals and health systems. Olive's portfolio centered on clearinghouse and patient access automation, prior authorization automation, claims status checks, eligibility verification, and process mining for revenue-cycle optimization. At its peak Olive raised more than $900M and reached a $4B valuation, but a series of strategic missteps, layoffs, and cash burn forced an orderly wind-down. In late 2023 Olive sold its clearinghouse and patient access business to Waystar, and in early 2024 sold its prior authorization business to Humata Health, then ceased operations. The Olive AI brand is no longer active and there is no
  public developer API, SDK, or open-source release; surviving capabilities live on inside Waystar and Humata Health.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/olive-ai.png
layout: provider
modified: '2026-09-15'
name: Olive AI
nav: Providers
network: true
overview: Olive AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Healthcare Automation, Revenue Cycle Management, Prior Authorization, and Patient Access.
random_paper: 30
score:
  band: minimal
  composite: 0.0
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
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/olive-ai/olive-ai-2026-06-20T190701.png
security:
- kind: domain-security
  name: Olive AI Domain Security
  slug: olive-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Olive AI Vulnerability Disclosure
  slug: olive-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Olive AI Trust Center
  slug: olive-ai-trust-center
  summary_line: SOC 2, PCI DSS, HIPAA
slug: olive-ai
tags:
- Healthcare
- Healthcare Automation
- Revenue Cycle Management
- Prior Authorization
- Patient Access
- Clearinghouse
- Claims
- Eligibility
- Process Mining
- RPA
- Artificial Intelligence
- Defunct
website: https://oliveai.com
---
