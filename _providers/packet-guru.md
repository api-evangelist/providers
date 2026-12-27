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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Packet Guru Agentic Access
  operation_count: 1
  slug: packet-guru-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://fp.packet.guru
  baseurl_source: declared
  description: The Connection API from Packet Guru — 1 operation(s) for connection.
  name: Packet Guru Connection API
  slug: packet-guru-connection-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/packet-guru/capabilities/packet-guru-capability-edges.yml
  title: Packet Guru Business Capability Map
  type: CapabilityMap
  url: capabilities/packet-guru-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/packet-guru/agentic-access/packet-guru-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/packet-guru-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/packet-guru/rules/packet-guru-rules.yml
  title: ''
  type: Spectral
  url: rules/packet-guru-rules.yml
- group: agent
  href: https://artifacts.apis.io/packet-guru/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/packet-guru/security/packet-guru-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/packet-guru-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/packet-guru/errors/packet-guru-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/packet-guru-problem-types.yml
- group: design
  href: https://artifacts.apis.io/packet-guru/conformance/packet-guru-conformance.yml
  title: ''
  type: Conformance
  url: conformance/packet-guru-conformance.yml
- group: agent
  href: https://artifacts.apis.io/packet-guru/llms/packet-guru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/packet-guru-llms.txt
- group: auth
  href: https://artifacts.apis.io/packet-guru/well-known/packet-guru-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/packet-guru-security.txt
- group: agent
  href: https://artifacts.apis.io/packet-guru/well-known/packet-guru-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/packet-guru-well-known.yml
- group: other
  href: https://artifacts.apis.io/packet-guru/hosts/packet-guru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/packet-guru-hosts.yml
- group: other
  href: https://artifacts.apis.io/packet-guru/vendors/packet-guru-vendors.yml
  title: ''
  type: Vendors
  url: vendors/packet-guru-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://packet.guru/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://packet.guru/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/packet-guru
- group: company
  title: ''
  type: Blog
  url: https://packet.guru/blog
- group: docs
  title: ''
  type: APIReference
  url: https://packet.guru/agents/reference
- group: auth
  href: https://artifacts.apis.io/packet-guru/security/packet-guru-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/packet-guru-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/packet-guru/security/packet-guru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/packet-guru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://packet.guru/
created: '2026-11-20'
description: Packet Guru provides a suite of network and privacy tools that let users check their public IP address, perform DNS lookups, run port scans, trace routes, and evaluate browser fingerprinting. The site offers utilities such as SSL certificate checking, encrypted client hello (ECH) detection, MAC address lookup, and various IP geolocation services. It also hosts guides for AI agents and crawlers, and presents a privacy & trust index to help understand how websites perceive a visitor's connection. The platform is an independent project not affiliated with any corporate entity, aiming to increase transparency of internet connectivity and security.
image: https://packet.guru/opengraph-image.jpg?opengraph-image.1vv7aa83g-ehi.jpg
layout: provider
modified: '2026-11-20'
name: Packet Guru
nav: Providers
network: true
overview: 'Packet Guru publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Connection API. Tagged areas include Company, Network Tools, Privacy, Security, and Utilities.


  The Packet Guru catalog on APIs.io includes 1 Spectral governance ruleset.


  Packet Guru''s developer surface includes engineering blog, API reference, and 18 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Packet Guru API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: packet-guru-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.1
      facet: regulatory
      mean: 13.2
      score: 20.5
      weight: 0.15
    base: 34.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.01
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 18.2
    contract_quality: 53.3
    developer_ergonomics: 11.0
    discoverability: 83.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Packet Guru Domain Security
  slug: packet-guru-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Packet Guru Vulnerability Disclosure
  slug: packet-guru-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: connection-selfcheck
  slug: packet-guru-connection-selfcheck
  url: https://artifacts.apis.io/packet-guru/skills/packet-guru-connection-selfcheck.md
slug: packet-guru
tags:
- Company
- Network Tools
- Privacy
- Security
- Utilities
- Open Source
website: https://packet.guru/
---
