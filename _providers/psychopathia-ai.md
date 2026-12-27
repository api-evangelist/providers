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
- group: auth
  href: https://artifacts.apis.io/psychopathia-ai/well-known/psychopathia-ai-psychopathia-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/psychopathia-ai-psychopathia-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.psychopathia.ai/security.html
- group: agent
  href: https://artifacts.apis.io/psychopathia-ai/llms/psychopathia-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/psychopathia-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/psychopathia-ai/well-known/psychopathia-ai-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/psychopathia-ai-www-security.txt
- group: auth
  href: https://artifacts.apis.io/psychopathia-ai/well-known/psychopathia-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/psychopathia-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/psychopathia-ai/well-known/psychopathia-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/psychopathia-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/psychopathia-ai/hosts/psychopathia-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/psychopathia-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/psychopathia-ai/vendors/psychopathia-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/psychopathia-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.psychopathia.ai/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.psychopathia.ai/privacy.html
- group: auth
  href: https://artifacts.apis.io/psychopathia-ai/security/psychopathia-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/psychopathia-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/psychopathia-ai/security/psychopathia-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/psychopathia-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://psychopathia.ai/
coverage:
  checked: '2026-11-22'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's hosts.
  evidence:
  - status: error
    url: https://api.psychopathia.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Psychopathia Machinalis is a research initiative presenting an atlas of 75 recurring AI failure patterns, detailing observations, competing explanations, evidence status, and potential interventions. It aims to provide a nosological framework for understanding pathologies in advanced artificial intelligence, supporting both scholarly analysis and practical mitigation strategies.
image: https://www.psychopathia.ai/assets/figures/PsychopathiaGA2color-social.jpeg
layout: provider
modified: '2026-11-22'
name: Psychopathia Machinalis
nav: Providers
network: true
overview: Psychopathia Machinalis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Research, Atlas, Pathology, and Framework.
random_paper: 20
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 11.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.88
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Psychopathia Machinalis Domain Security
  slug: psychopathia-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Psychopathia Machinalis Vulnerability Disclosure
  slug: psychopathia-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: psychopathia-ai
tags:
- Artificial Intelligence
- Research
- Atlas
- Pathology
- Framework
website: https://psychopathia.ai/
---
