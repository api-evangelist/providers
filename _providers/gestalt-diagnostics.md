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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/gestalt-diagnostics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gestalt-diagnostics/conformance/gestalt-diagnostics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gestalt-diagnostics-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gestalt-diagnostics/llms/gestalt-diagnostics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gestalt-diagnostics-llms.txt
- group: other
  href: https://artifacts.apis.io/gestalt-diagnostics/hosts/gestalt-diagnostics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gestalt-diagnostics-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://gestaltdiagnostics.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://gestaltdiagnostics.com/team/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gestaltdiagnostics
- group: auth
  href: https://artifacts.apis.io/gestalt-diagnostics/security/gestalt-diagnostics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gestalt-diagnostics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gestaltdiagnostics.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://gestaltdiagnostics.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://gestaltdiagnostics.com/developers/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gestaltdiagnostics.com/privacy-policy
created: '2026-12-02'
description: Gestalt Diagnostics provides digital pathology and AI solutions for health systems, laboratories, and hospitals. Their platform includes PathFlow® digital pathology tools, health data cloud services, and AI custom solutions to improve diagnostic workflows and research. The company also offers IT staff augmentation, LIS migration, and outsourced support, serving a broad range of healthcare providers with enterprise IT services.
image: https://gestaltdiagnostics.com/wp-content/uploads/2025/08/top10logo-300h.webp
layout: provider
modified: '2026-12-02'
name: Gestalt Diagnostics
nav: Providers
network: true
overview: 'Gestalt Diagnostics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Pathology, Healthcare AI, Enterprise IT Services, and Diagnostics.


  Gestalt Diagnostics'' developer surface includes documentation and 11 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 12.1
      score: 9.4
      weight: 0.15
    base: 15.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.97
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 24.9
    discoverability: 58.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.0
  provenance:
    conformance: first-party
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gestalt-diagnostics/gestalt-diagnostics-2026-12-08T211914.png
security:
- kind: domain-security
  name: Gestalt Diagnostics Domain Security
  slug: gestalt-diagnostics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gestalt-diagnostics
tags:
- Company
- Digital Pathology
- Healthcare AI
- Enterprise IT Services
- Diagnostics
website: https://gestaltdiagnostics.com/
---
