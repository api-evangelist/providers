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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Nu Quantum provides quantum networking APIs for managing quantum devices and network resources.
  name: Nu Quantum API
  slug: nu-quantum-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/nu-quantum/hosts/nu-quantum-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nu-quantum-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nu-quantum.com/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nu-quantum.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.nu-quantum.com/news
- group: auth
  href: https://artifacts.apis.io/nu-quantum/security/nu-quantum-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nu-quantum-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nu-quantum/security/nu-quantum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nu-quantum-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nu-quantum.com/
coverage:
  checked: '2026-12-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.nu-quantum.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Nu Quantum develops quantum networking technology that enables modular scaling of quantum computers. By weaving together quantum processors with photonic interconnects, Nu Quantum aims to create distributed quantum architectures for cloud, AI, and HPC workloads. The company offers hardware and software solutions to accelerate the deployment of fault‑tolerant quantum systems, targeting enterprise and research customers worldwide.
image: https://framerusercontent.com/images/KoCXCG7RSqyJW3tuEx9uzgXc4L8.png
layout: provider
modified: '2026-12-17'
name: Nu Quantum
nav: Providers
network: true
overview: Nu Quantum is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Quantum, Networking, Hardware, and Software.
random_paper: 11
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 15.1
      score: 22.7
      weight: 0.15
    base: 10.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.67
  coverage:
    artifact_dirs: 7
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
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nu Quantum Domain Security
  slug: nu-quantum-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Nu Quantum Vulnerability Disclosure
  slug: nu-quantum-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: nu-quantum
tags:
- Company
- Quantum
- Networking
- Hardware
- Software
website: https://www.nu-quantum.com/
---
