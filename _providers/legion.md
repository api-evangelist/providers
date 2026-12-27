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
  href: https://artifacts.apis.io/legion/security/legion-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/legion-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/legion/security/legion-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/legion-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/legion/security/legion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/legion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.legionsecurity.ai/
- group: company
  title: ''
  type: About
  url: https://www.legionsecurity.ai/about
- group: company
  title: ''
  type: Blog
  url: https://www.legionsecurity.ai/resources
- group: operate
  title: ''
  type: Support
  url: https://www.legionsecurity.ai/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.legionsecurity.ai/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://trust.legionsecurity.ai/
- group: auth
  title: ''
  type: Security
  url: https://www.legionsecurity.ai/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/legion/well-known/legion-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/legion-security.txt
- group: agent
  href: https://artifacts.apis.io/legion/well-known/legion-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/legion-well-known.yml
- group: agent
  href: https://artifacts.apis.io/legion/llms/legion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/legion-llms.txt
- group: company
  title: ''
  type: Careers
  url: https://careers.legionsecurity.ai/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/LegionSecAI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/legion-security-ai/
- group: other
  href: https://artifacts.apis.io/legion/privacy/legion-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/legion-privacy-policy.yml
created: '2026-07-17'
description: 'Legion Security is a browser-native AI SOC analyst that learns a security team''s real workflows from inside the browser and then helps execute and automate them in phases: Learning Mode captures and maps how analysts actually work, Guided Mode runs those workflows with a human in the loop, and Autonomous Mode takes over the steps the team has signed off on. The platform targets alert triage, investigation, and evidence gathering in the security operations center, positioning agentic AI as a dependable teammate rather than a black box, with every captured insight visible and every action explainable. Legion Security operates a SafeBase trust center and publishes SOC 2 Type 2, ISO/IEC 27001:2022, ISO/IEC 42001:2023, HIPAA, and CSA STAR Level 1 compliance documentation. The company is seed-stage and backed by Accel; it publishes no public developer API at this time.'
image: https://cdn.prod.website-files.com/686e7e1928c1cbf8955ee16a/6889fa496b0b9878ee99712b_og.jpg
layout: provider
modified: '2026-07-19'
name: Legion Security
nav: Providers
network: true
overview: 'Legion Security is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud Saas, Security, Security Operations, and Cybersecurity.


  Legion Security''s developer surface includes engineering blog, support, and 15 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.91
      facet: regulatory
      mean: 15.1
      score: 21.2
      weight: 0.15
    base: 12.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.58
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/legion/legion-2026-07-25T224835.png
security:
- kind: domain-security
  name: Legion Security Domain Security
  slug: legion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Legion Security Vulnerability Disclosure
  slug: legion-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Legion Security Trust Center
  slug: legion-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001:2022, ISO/IEC 42001:2023, HIPAA, CSA STAR Level 1
slug: legion
tags:
- Company
- Cloud Saas
- Security
- Security Operations
- Cybersecurity
- Artificial Intelligence
- AI Agents
- SOC
- Threat Detection
- Incident Response
website: https://www.legionsecurity.ai/
---
