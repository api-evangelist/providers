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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: NetRise provides a developer portal and documentation for its software supply chain security platform, but no machine‑readable API contract was found.
  name: NetRise API
  slug: netrise-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/netrise/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.netrise.io/security
- group: auth
  href: https://artifacts.apis.io/netrise/security/netrise-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/netrise-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/netrise/llms/netrise-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/netrise-llms.txt
- group: other
  href: https://artifacts.apis.io/netrise/hosts/netrise-hosts.yml
  title: ''
  type: Hosts
  url: hosts/netrise-hosts.yml
- group: other
  href: https://artifacts.apis.io/netrise/vendors/netrise-vendors.yml
  title: ''
  type: Vendors
  url: vendors/netrise-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.netrise.io/terms-of-service
- group: auth
  href: https://artifacts.apis.io/netrise/security/netrise-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/netrise-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/netrise/security/netrise-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/netrise-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/netrise/security/netrise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netrise-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.netrise.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.netrise.io/resources?product-documents
- group: company
  title: ''
  type: Blog
  url: https://www.netrise.io/blog
- group: operate
  title: ''
  type: Support
  url: https://www.netrise.io/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.netrise.io/newsroom
- group: company
  title: ''
  type: Careers
  url: https://www.netrise.io/company/careers
- group: company
  title: ''
  type: Partners
  url: https://www.netrise.io/partners
coverage:
  checked: '2026-12-16'
  detail: Documentation pages are HTML without a machine‑readable OpenAPI/GraphQL spec, and no spec was discovered after exhaustive probing.
  evidence:
  - status: 200
    url: https://www.netrise.io/resources?product-documents
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: NetRise provides software supply chain security solutions, offering products such as Turbine for SBOM generation, Provenance for open‑source component risk analysis, and ZeroLens for binary vulnerability detection. The platform helps enterprises uncover hidden risks in compiled code, manage third‑party dependencies, and comply with regulations like the EU Cyber Resilience Act. NetRise serves industries including government, financial services, critical infrastructure, healthcare, and telecommunications, delivering comprehensive visibility and remediation tools across the software lifecycle.
layout: provider
modified: '2026-12-16'
name: NetRise
nav: Providers
network: true
overview: 'NetRise is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software, Security, Supply Chain, SBOM, and Open Source.


  NetRise''s developer surface includes documentation, engineering blog, support, and 14 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 16.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.54
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 62.5
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.5
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NetRise Domain Security
  slug: netrise-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: NetRise Vulnerability Disclosure
  slug: netrise-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: NetRise Trust Center
  slug: netrise-trust-center
  summary_line: SOC 2
slug: netrise
tags:
- Software
- Security
- Supply Chain
- SBOM
- Open Source
website: https://www.netrise.io/
---
