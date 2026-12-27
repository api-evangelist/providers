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
  href: https://artifacts.apis.io/flowscope/security/flowscope-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/flowscope-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/flowscope/security/flowscope-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flowscope-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flowscope/security/flowscope-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flowscope-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flowscope.com
- group: company
  title: ''
  type: Blog
  url: https://www.flowscope.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.flowscope.com/blog/rss.xml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flowscope.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flowscope.com/privacy
- group: auth
  href: https://artifacts.apis.io/flowscope/well-known/flowscope-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flowscope-security.txt
- group: agent
  href: https://artifacts.apis.io/flowscope/well-known/flowscope-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flowscope-well-known.yml
- group: agent
  href: https://artifacts.apis.io/flowscope/llms/flowscope-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flowscope-llms.txt
- group: auth
  title: ''
  type: Security
  url: https://trust.flowscope.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.flowscope.com/
- group: other
  href: https://artifacts.apis.io/flowscope/privacy/flowscope-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flowscope-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flowscope/compliance/flowscope-compliance.yml
  title: ''
  type: Attestations
  url: compliance/flowscope-compliance.yml
created: '2026-07-17'
description: Flowscope is an AI-native process-automation firm (Y Combinator, Spring 2026) that deploys agents to observe how a business actually runs, map and redesign its workflows, then ship the automation into production on top of existing systems in days rather than months. It positions itself as the AI team for mid-market operating businesses that do not have one, selling services-as-software with outcome-aligned pricing rather than a self-serve developer API. Founded in 2025 in San Francisco by Samuel Mirpuri (ex-McKinsey QuantumBlack) and Javier Leguina (founding engineer, ModelML), Flowscope runs forward-deployed agents that shadow employees, baseline the process, redesign the work, and write back into legacy systems of record while a human core keeps judgment and accountability in the loop.
image: https://www.flowscope.com/wordmarks/wordmark-1200x630.png
layout: provider
modified: '2026-07-19'
name: Flowscope
nav: Providers
network: true
overview: 'Flowscope is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Automation, Process Automation, and Agents.


  Flowscope''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    base: 14.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.49
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 16.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flowscope/flowscope-2026-08-07T165522.png
security:
- kind: domain-security
  name: Flowscope Domain Security
  slug: flowscope-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Flowscope Vulnerability Disclosure
  slug: flowscope-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Flowscope Trust Center
  slug: flowscope-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR, CCPA
slug: flowscope
tags:
- Company
- Artificial Intelligence
- Automation
- Process Automation
- Agents
- Consulting
- Services-as-Software
- Y Combinator
website: https://www.flowscope.com
---
