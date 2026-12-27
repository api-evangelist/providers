---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  url: https://www.phaidra.ai/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.phaidra.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.phaidra.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.phaidra.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.phaidra.ai/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.phaidra.ai/security
- group: auth
  href: https://artifacts.apis.io/phaidra/security/phaidra-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/phaidra-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/phaidra/security/phaidra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phaidra-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/phaidra/terms/phaidra-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/phaidra-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/phaidra/privacy/phaidra-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/phaidra-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/phaidra/compliance/phaidra-compliance.yml
  title: ''
  type: Attestations
  url: compliance/phaidra-compliance.yml
- group: other
  href: https://artifacts.apis.io/phaidra/eligibility/phaidra-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/phaidra-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/phaidra/data-license/phaidra-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/phaidra-data-license.yml
created: '2026-07-17'
description: Phaidra builds AI agents for autonomous data center and industrial operations, using reinforcement learning to control cooling, power, and workloads in mission-critical facilities. Its products include Phaidra Prism, an LLM for data center operations that helps technicians identify, prioritize, and resolve infrastructure issues, and Phaidra Factory, self-learning AI agents that continuously monitor and optimize thermal reliability, energy efficiency, and IT capacity to maximize tokens per watt across AI factories. Phaidra is an enterprise vendor with no public API or developer program; this profile captures its public security, compliance, and web posture. Backed by Index Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/phaidra.png
layout: provider
modified: '2026-10-06'
name: Phaidra
nav: Providers
network: true
overview: 'Phaidra is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Data Center, Industrial Automation, and Reinforcement Learning.


  Phaidra''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 13.2
      score: 13.1
      weight: 0.15
    base: 14.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.63
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/phaidra/phaidra-2026-09-02T151128.png
security:
- kind: domain-security
  name: Phaidra Domain Security
  slug: phaidra-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Phaidra Trust Center
  slug: phaidra-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001:2013
slug: phaidra
tags:
- Company
- Artificial Intelligence
- Data Center
- Industrial Automation
- Reinforcement Learning
- Energy Efficiency
- Autonomous Control
website: https://www.phaidra.ai/
---
