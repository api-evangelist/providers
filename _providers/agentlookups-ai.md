---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: Checks a contractor's license by number or business name in official licensing-board records.
  name: Plumbline
  slug: plumbline
- description: What US pharmacies pay for a drug (CMS NADAC), a fair cash-price range, FDA generic equivalents and Medicare negotiated prices.
  name: CounterScript
  slug: counterscript
- description: Federal environmental records near a US address, drinking-water violations by county, and address due-diligence layers.
  name: GroundTruth
  slug: groundtruth
- description: Whether a Maryland property assessment is fair next to similar homes, with the appeal windows.
  name: Overassessed
  slug: overassessed
- description: Which governments make law at a US address, and the original text of US law with its citation, source and date.
  name: GroundRules
  slug: groundrules
- description: 'What labs, regulators and recalls have found in US packaged foods: lab results for metals and plastic chemicals, FDA recalls, additive rules, and FDA''s typical levels for each kind of food.'
  name: Spoon Scout
  slug: spoon-scout
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/agentlookups-ai/llms/agentlookups-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentlookups-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/agentlookups-ai/mcp/agentlookups-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentlookups-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/agentlookups-ai/well-known/agentlookups-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentlookups-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentlookups-ai/hosts/agentlookups-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentlookups-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/agentlookups-ai/security/agentlookups-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentlookups-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentlookups.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://agentlookups.ai/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://agentlookups.ai/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://agentlookups.ai/docs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentlookups.ai/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentlookups.ai/terms/
- group: commercial
  href: https://artifacts.apis.io/agentlookups-ai/terms/agentlookups-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentlookups-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agentlookups-ai/privacy/agentlookups-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentlookups-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agentlookups-ai/eligibility/agentlookups-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agentlookups-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agentlookups-ai/ai-preferences/agentlookups-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agentlookups-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agentlookups-ai/data-license/agentlookups-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agentlookups-ai-data-license.yml
created: '2026-10-29'
description: agentlookups.ai provides a suite of public‑record lookup tools for consumers and agents, offering APIs for contractor license verification, drug price transparency, environmental record access, and property‑assessment fairness. The platform hosts six services—license, drug price, environmental, property, food, and water—each exposed via a simple, unauthenticated MCP (Machine‑Connect‑Protocol) endpoint that returns JSON. Documentation is available at /docs/, with privacy and terms pages. The service is operated by TopHat Monkey Software LLC and aims to champion open data for everyday decisions.
image: https://agentlookups.ai/favicon.svg
layout: provider
mcp_servers:
- description: Remote MCP server at contractors.agentlookups.ai.
  name: agentlookups-ai MCP Server
  slug: agentlookups-ai-mcp-yml
modified: '2026-10-29'
name: agentlookups-ai
nav: Providers
network: true
overview: 'agentlookups-ai is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Public Records, Consumer Tools, Data, and Beta.


  agentlookups-ai''s developer surface includes documentation, API reference, getting-started guide, and 13 more developer resources.'
plans:
- name: agentlookups-ai Plans Pricing
  plan_count: 0
  slug: agentlookups-ai-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 19.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.31
  coverage:
    artifact_dirs: 26
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 71.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.3
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agentlookups-ai/agentlookups-ai-2026-11-03T120403.png
security:
- kind: authentication
  name: agentlookups-ai Authentication
  slug: agentlookups-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: agentlookups-ai Domain Security
  slug: agentlookups-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: agentlookups-ai
tags:
- Public Records
- Consumer Tools
- Data
- Beta
website: https://agentlookups.ai/
---
