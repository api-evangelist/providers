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
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 11.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference listed on the website
  name: WPFormation API
  slug: wpformation-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/wpformation-com/security/wpformation-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/wpformation-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/wpformation-com/llms/wpformation-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wpformation-com-llms.txt
- group: other
  href: https://artifacts.apis.io/wpformation-com/a2a/wpformation-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/wpformation-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/wpformation-com/well-known/wpformation-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wpformation-com-security.txt
- group: agent
  href: https://artifacts.apis.io/wpformation-com/well-known/wpformation-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wpformation-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/wpformation-com/hosts/wpformation-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wpformation-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wpformation-com/vendors/wpformation-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wpformation-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wpformation.com/mentions-legales/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wpformation.com/politique-de-confidentialite/
- group: auth
  href: https://artifacts.apis.io/wpformation-com/security/wpformation-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wpformation-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wpformation-com/security/wpformation-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wpformation-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wpformation.com/
coverage:
  checked: '2026-11-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the API host.
  evidence:
  - status: 404
    url: https://api.wpformation.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-29'
description: WPFormation provides WordPress tutorials, tools, and professional services since 2012. The site offers a large library of over 300 French-language tutorials covering installation, migration, theme and plugin development, SEO, security, and AI integration. It also runs a public MCP (Machine-Readable API Catalog) for WordPress tools, offers paid training and consulting, and maintains open-source utilities for WordPress site analysis and optimization. The company is run by Fabrice Ducarme, a certified Qualiopi trainer, and serves over 1,500 professionals with custom WordPress solutions.
image: https://wpformation.com/image-partage/accueil/
layout: provider
modified: '2026-11-29'
name: WPFormation
nav: Providers
network: true
overview: WPFormation is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include WordPress, Tutorials, Artificial Intelligence, Training, and Consulting.
random_paper: 10
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.23
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WPFormation Domain Security
  slug: wpformation-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: WPFormation Vulnerability Disclosure
  slug: wpformation-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: wpformation-com
tags:
- WordPress
- Tutorials
- Artificial Intelligence
- Training
- Consulting
website: https://wpformation.com/
---
