---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ManageLM provides a RESTful API for managing agents, LLM configuration, and tasks as documented in the ManageLM Documentation.
  name: ManageLM API
  slug: managelm-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/managelm-com/plans/managelm-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/managelm-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/managelm-com/conformance/managelm-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/managelm-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/managelm-com/llms/managelm-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/managelm-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/managelm-com/well-known/managelm-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/managelm-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/managelm-com/hosts/managelm-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/managelm-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/managelm-com/vendors/managelm-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/managelm-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/managelm-com/packages/managelm-com-packages.yml
  title: ''
  type: SDKs
  url: packages/managelm-com-packages.yml
- group: build
  href: https://artifacts.apis.io/managelm-com/packages/managelm-com-packages.yml
  title: ''
  type: Packages
  url: packages/managelm-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://managelm.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://managelm.com/legal/privacy.html
- group: start
  title: ''
  type: GettingStarted
  url: https://app.managelm.com/doc/#quick-start
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/managelm
- group: auth
  href: https://artifacts.apis.io/managelm-com/security/managelm-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/managelm-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://managelm.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/managelm/claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/managelm/openclaw-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/managelm/chatgpt-plugin
coverage:
  checked: '2026-11-17'
  detail: Documentation is HTML only and provides no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contracts.
  evidence:
  - status: 200
    url: https://www.managelm.com/doc/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: ManageLM provides an AI‑driven platform for Linux and Windows server management. It offers automated security, compliance, monitoring, PKI, backups, credential rotation and more, all controllable via natural‑language prompts. The solution runs on privately‑hosted LLMs, ensuring data stays on‑premises while delivering intelligent, conversational IT operations.
image: https://www.managelm.com/assets/screenshots/screenshot0.webp
layout: provider
modified: '2026-11-17'
name: ManageLM
nav: Providers
network: true
overview: 'ManageLM is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Server Management, Linux, Windows, and Security.


  ManageLM''s developer surface includes getting-started guide and 16 more developer resources.'
plans:
- name: ManageLM Plans Pricing
  plan_count: 4
  slug: managelm-com-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 15.1
      score: 20.5
      weight: 0.15
    base: 23.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.62
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 24.9
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 24.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/managelm-com/managelm-com-2026-12-08T225903.png
security:
- kind: domain-security
  name: ManageLM Domain Security
  slug: managelm-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: managelm-com
tags:
- Artificial Intelligence
- Server Management
- Linux
- Windows
- Security
- Automation
website: https://managelm.com/
---
