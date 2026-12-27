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
    agent_skills: verified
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/linagora/hosts/linagora-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linagora-hosts.yml
- group: build
  href: https://artifacts.apis.io/linagora/packages/linagora-packages.yml
  title: ''
  type: SDKs
  url: packages/linagora-packages.yml
- group: build
  href: https://artifacts.apis.io/linagora/packages/linagora-packages.yml
  title: ''
  type: Packages
  url: packages/linagora-packages.yml
- group: auth
  href: https://artifacts.apis.io/linagora/security/linagora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linagora-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://linagora.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.linagora.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/linagora
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://linagora.com/privacy
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/linagora/mcp-twake-ai
coverage:
  checked: '2026-11-24'
  detail: docs.linagora.com renders only a "Docs" shell with no API reference, and the LinShare repo ships only swagger generator configs (no paths), so no published contract exists for the self-hosted products.
  evidence:
  - status: 200
    url: https://docs.linagora.com/
  - status: 404
    url: https://docs.linagora.com/llms.txt
  - status: 200
    url: https://raw.githubusercontent.com/linagora/linshare-core/master/src/main/resources/openapi-configuration-userv2.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Linagora is a French open-source software company (Paris) that builds sovereign collaboration and messaging software, including the Twake Workplace suite (Twake Mail on JMAP, Twake Drive, Twake Chat on Matrix), LinShare secure file sharing, the Cozy personal cloud stack and the OpenRAG retrieval stack. Its products are self-hosted or hosted per customer, and their APIs (LinShare REST, JMAP, Cozy stack) are documented with each product rather than as a single public Linagora API.
layout: provider
modified: '2026-11-24'
name: Linagora
nav: Providers
network: true
overview: 'Linagora is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Open Source, Collaboration, Email, and File Sharing.


  Linagora''s developer surface includes documentation and 8 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 11.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.09
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 44.6
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linagora/linagora-2026-12-08T224744.png
security:
- kind: domain-security
  name: Linagora Domain Security
  slug: linagora-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: linagora
tags:
- Company
- Open Source
- Collaboration
- Email
- File Sharing
- JMAP
- France
website: https://linagora.com/
---
