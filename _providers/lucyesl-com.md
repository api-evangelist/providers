---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    consent_identity: signal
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Developer API for LucyESL platform, documented at the developer portal.
  name: LucyESL API
  slug: lucyesl-api
- description: 'LucyESL API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: LucyESL API
  slug: lucyesl-com-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/lucyesl-com/plans/lucyesl-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lucyesl-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lucyesl-com/rules/lucyesl-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lucyesl-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lucyesl-com/vocabulary/lucyesl-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lucyesl-com-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/lucyesl-com/security/lucyesl-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/lucyesl-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/lucyesl-com/conformance/lucyesl-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lucyesl-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lucyesl-com/llms/lucyesl-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lucyesl-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/lucyesl-com/mcp/lucyesl-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lucyesl-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/lucyesl-com/well-known/lucyesl-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lucyesl-com-security.txt
- group: agent
  href: https://artifacts.apis.io/lucyesl-com/well-known/lucyesl-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lucyesl-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lucyesl-com/hosts/lucyesl-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lucyesl-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/lucyesl-com/security/lucyesl-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lucyesl-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lucyesl-com/security/lucyesl-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lucyesl-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lucyesl.com/
coverage:
  detail: The developer portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://lucyesl.com/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: LucyESL operates lucyesl.com, providing an online platform for teachers and students in Korea. The service offers job listings, salary data, and educational resources, complying with Korea's Personal Information Protection Act (PIPA). It collects user data such as email, encrypted passwords, and optional profile information to personalize experiences. LucyESL emphasizes data privacy, retention policies, and user rights, as detailed in its comprehensive privacy policy.
image: https://lucyesl.com/assets/og-korea-clearly.jpg?v=20261031
layout: provider
mcp_servers:
- description: Remote MCP server at lucyesl.com.
  name: LucyESL MCP Server
  slug: lucyesl-com-mcp-yml
modified: '2026-11-17'
name: LucyESL
nav: Providers
network: true
overview: 'LucyESL is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Platform, South Korea, and Privacy.


  The LucyESL catalog on APIs.io includes 1 Spectral governance ruleset.'
plans:
- name: LucyESL Plans Pricing
  plan_count: 7
  slug: lucyesl-com-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: LucyESL API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: lucyesl-com-rules
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.11
      facet: regulatory
      mean: 18.4
      score: 19.1
      weight: 0.15
    base: 19.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.73
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 11.9
    developer_ergonomics: 0.0
    discoverability: 76.7
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lucyesl-com/lucyesl-com-2026-12-08T225515.png
security:
- kind: domain-security
  name: LucyESL Domain Security
  slug: lucyesl-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LucyESL Vulnerability Disclosure
  slug: lucyesl-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lucyesl-com
tags:
- Company
- Education
- Platform
- South Korea
- Privacy
website: https://lucyesl.com/
---
