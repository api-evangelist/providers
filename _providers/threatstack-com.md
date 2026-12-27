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
    cli: full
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
api_count: 0
artifact_total: 1
common:
- group: build
  href: https://artifacts.apis.io/threatstack-com/cli/threatstack-com-cli.yml
  title: ''
  type: CLI
  url: cli/threatstack-com-cli.yml
- group: other
  href: https://artifacts.apis.io/threatstack-com/hosts/threatstack-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/threatstack-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/threatstack-com/packages/threatstack-com-packages.yml
  title: ''
  type: SDKs
  url: packages/threatstack-com-packages.yml
- group: build
  href: https://artifacts.apis.io/threatstack-com/packages/threatstack-com-packages.yml
  title: ''
  type: Packages
  url: packages/threatstack-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/threatstack-com/security/threatstack-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/threatstack-com-domain-security.yml
- group: other
  title: F5 Distributed Cloud App Infrastructure Protection
  type: Successor
  url: https://www.f5.com/glossary/threat-stack
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/threatstack
coverage:
  checked: '2026-12-24'
  detail: Threat Stack was absorbed into F5 as Distributed Cloud AIP and every threatstack.com host, including the former v2 API base app.threatstack.com and apidocs.threatstack.com, no longer resolves in DNS, leaving only the archived GitHub org and an F5 glossary page.
  evidence:
  - status: 0
    url: https://threatstack.com/
  - status: 0
    url: https://apidocs.threatstack.com/v2/
  - status: 0
    url: https://app.threatstack.com/
  - status: 200
    url: https://www.f5.com/glossary/threat-stack
  - status: 200
    url: https://github.com/threatstack
  reason: defunct
  state: none
created: '2026-12-24'
description: Threat Stack was a Boston cloud security company whose platform combined rules and machine learning to detect threats across cloud provider APIs, virtual machines, containers and Kubernetes, exposed through a Hawk-authenticated v2 REST API, a Go CLI and agent deployment tooling. F5 acquired it and renamed the product F5 Distributed Cloud App Infrastructure Protection (AIP); the threatstack.com domain no longer resolves.
layout: provider
modified: '2026-12-24'
name: Threat Stack
nav: Providers
network: true
overview: 'Threat Stack is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud Security, Intrusion Detection, Kubernetes, and Containers.


  Threat Stack''s developer surface includes CLI and 6 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Threat Stack Domain Security
  slug: threatstack-com-domain-security
  summary_line: DMARC
slug: threatstack-com
tags:
- Company
- Cloud Security
- Intrusion Detection
- Kubernetes
- Containers
- Acquired
- Defunct
---
