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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/localcmd-app/llms/localcmd-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/localcmd-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/localcmd-app/well-known/localcmd-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/localcmd-app-security.txt
- group: agent
  href: https://artifacts.apis.io/localcmd-app/well-known/localcmd-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/localcmd-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/localcmd-app/hosts/localcmd-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/localcmd-app-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://localcmd.app/terms
- group: operate
  title: ''
  type: Support
  url: https://localcmd.app/support
- group: auth
  title: ''
  type: Security
  url: https://localcmd.app/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://localcmd.app/privacy
- group: auth
  href: https://artifacts.apis.io/localcmd-app/security/localcmd-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/localcmd-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/localcmd-app/security/localcmd-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/localcmd-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://localcmd.app/
coverage:
  checked: '2026-11-17'
  detail: The provider's website offers public documentation but no discoverable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://localcmd.app
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Local Commander is a service that connects large language model AIs like ChatGPT and Claude to multiple personal computers, enabling users to issue commands, retrieve files, and run tasks across devices from a single chat interface. It supports Windows, macOS, and Linux agents, offers granular permission controls, and provides a web dashboard for monitoring task status, usage statistics, and security settings. The platform emphasizes privacy, with optional data retention and no default cloud archiving of command outputs.
image: https://localcmd.app/assets/social-preview-v3.png
layout: provider
modified: '2026-11-17'
name: Local Commander
nav: Providers
network: true
overview: 'Local Commander is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Remote-Computing, Automation, Productivity, and Company.


  Local Commander''s developer surface includes support and 10 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.24
      facet: regulatory
      mean: 15.1
      score: 23.4
      weight: 0.15
    base: 12.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.43
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 4.7
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 13.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/localcmd-app/localcmd-app-2026-12-08T225114.png
security:
- kind: domain-security
  name: Local Commander Domain Security
  slug: localcmd-app-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Local Commander Vulnerability Disclosure
  slug: localcmd-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: localcmd-app
tags:
- Artificial Intelligence
- Remote-Computing
- Automation
- Productivity
- Company
website: https://localcmd.app/
---
