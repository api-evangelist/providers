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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API and MCP for Hvilken AI data, as described on the Integrasjoner page.
  name: Hvilken AI API
  slug: hvilken-ai-api
- description: 'Hvilken AI API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: Hvilken AI API
  slug: hvilkenai-no-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/hvilkenai-no/rules/hvilkenai-no-rules.yml
  title: ''
  type: Spectral
  url: rules/hvilkenai-no-rules.yml
- group: design
  href: https://artifacts.apis.io/hvilkenai-no/vocabulary/hvilkenai-no-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hvilkenai-no-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/hvilkenai-no/security/hvilkenai-no-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/hvilkenai-no-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/hvilkenai-no/conformance/hvilkenai-no-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hvilkenai-no-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hvilkenai-no/llms/hvilkenai-no-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hvilkenai-no-llms.txt
- group: auth
  href: https://artifacts.apis.io/hvilkenai-no/well-known/hvilkenai-no-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hvilkenai-no-security.txt
- group: agent
  href: https://artifacts.apis.io/hvilkenai-no/well-known/hvilkenai-no-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hvilkenai-no-well-known.yml
- group: other
  href: https://artifacts.apis.io/hvilkenai-no/hosts/hvilkenai-no-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hvilkenai-no-hosts.yml
- group: other
  href: https://artifacts.apis.io/hvilkenai-no/vendors/hvilkenai-no-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hvilkenai-no-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hvilkenai-no/security/hvilkenai-no-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hvilkenai-no-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hvilkenai-no/security/hvilkenai-no-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hvilkenai-no-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hvilkenai.no/
- group: start
  title: ''
  type: GettingStarted
  url: https://hvilkenai.no/ai-test/
- group: commercial
  title: ''
  type: Pricing
  url: https://hvilkenai.no/priser/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hvilkenai.no/vilkar/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hvilkenai.no/personvern/
created: '2026-11-11'
description: Hvilken AI provides a free AI recommendation test for Norwegian users, comparing over 350 models across tasks like writing, coding, research, and image generation. The site offers independent evaluations, pricing comparisons, and API guidance, helping individuals and businesses choose suitable AI tools without requiring login.
image: https://hvilkenai.no/widget/daily.png
layout: provider
modified: '2026-11-11'
name: Hvilken AI
nav: Providers
network: true
overview: 'Hvilken AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The Hvilken AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Hvilken AI''s developer surface includes getting-started guide, pricing, and 14 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Hvilken AI API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: hvilkenai-no-rules
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 20.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.29
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.8
    catalog_earned_first_party: 0.0
    catalog_gap: 82.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 22.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hvilkenai-no/hvilkenai-no-2026-12-08T215534.png
security:
- kind: domain-security
  name: Hvilken AI Domain Security
  slug: hvilkenai-no-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hvilken AI Vulnerability Disclosure
  slug: hvilkenai-no-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hvilkenai-no
tags:
- Company
website: https://hvilkenai.no/
---
