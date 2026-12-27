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
api_count: 1
apis:
- description: Neomatter provides an AI‑powered legal request automation platform. Public API specifications were not found.
  name: Neomatter API
  slug: neomatter-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://neomatter.com/trust
- group: agent
  href: https://artifacts.apis.io/neomatter/llms/neomatter-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neomatter-llms.txt
- group: auth
  href: https://artifacts.apis.io/neomatter/well-known/neomatter-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/neomatter-security.txt
- group: auth
  href: https://artifacts.apis.io/neomatter/well-known/neomatter-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/neomatter-app-security.txt
- group: agent
  href: https://artifacts.apis.io/neomatter/well-known/neomatter-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/neomatter-well-known.yml
- group: other
  href: https://artifacts.apis.io/neomatter/hosts/neomatter-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/neomatter-hosts.yml
- group: other
  href: https://artifacts.apis.io/neomatter/vendors/neomatter-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/neomatter-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://neomatter.com/terms
- group: operate
  title: ''
  type: Support
  url: https://neomatter.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.neomatter.com/
- group: auth
  title: ''
  type: Security
  url: https://neomatter.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://neomatter.com/privacy
- group: auth
  href: https://artifacts.apis.io/neomatter/security/neomatter-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/neomatter-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/neomatter/security/neomatter-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/neomatter-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/neomatter/security/neomatter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neomatter-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neomatter.com
coverage:
  checked: '2026-12-23'
  detail: No public OpenAPI, AsyncAPI, GraphQL or other spec could be discovered despite accessible documentation pages.
  evidence:
  - status: 0
    url: https://api.neomatter.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Neomatter provides an AI‑powered platform that automates legal request intake, analysis, redlining and response for in‑house legal teams. Leveraging natural‑language processing, the service integrates with email, Slack and Microsoft Teams to capture requests, then generates draft replies and contract edits which lawyers review and finalize. Based in San Francisco, the company (legal name Lightfield, Inc.) focuses on streamlining legal operations, reducing turnaround time, and improving consistency across corporate legal workflows.
image: https://neomatter.com/og/neomatter.png
layout: provider
modified: '2026-12-23'
name: Neomatter
nav: Providers
network: true
overview: 'Neomatter is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Legal AI, In-House Legal, Contract Automation, Software-as-a-Service, and Startups.


  Neomatter''s developer surface includes support and 15 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 17.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.2
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 75.0
    operational_transparency: 23.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Neomatter Domain Security
  slug: neomatter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Neomatter Vulnerability Disclosure
  slug: neomatter-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Neomatter Trust Center
  slug: neomatter-trust-center
  summary_line: SOC 2
slug: neomatter
tags:
- Legal AI
- In-House Legal
- Contract Automation
- Software-as-a-Service
- Startups
website: https://neomatter.com
---
