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
- description: API endpoints for Adni platform (no public contract discovered).
  name: Adni API
  slug: adni-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/adni/llms/adni-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adni-llms.txt
- group: other
  href: https://artifacts.apis.io/adni/hosts/adni-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adni-hosts.yml
- group: other
  href: https://artifacts.apis.io/adni/vendors/adni-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adni-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.adni.co/blog
- group: auth
  href: https://artifacts.apis.io/adni/security/adni-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adni-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.adni.co/
coverage:
  checked: '2026-12-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract files were found on the provider's hosts.
  evidence:
  - status: 522
    url: https://api.adni.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Adni is a professional networking platform dedicated to healthcare workers. Founded by nurses, it connects clinicians and allied health professionals with career opportunities, community support, and resources to empower the healthcare workforce. The service aims to streamline job searching, foster peer connections, and provide tools for career growth in the medical field.
layout: provider
modified: '2026-12-06'
name: Adni
nav: Providers
network: true
overview: 'Adni is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Networking, Platform, Careers, and Startups.


  Adni''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 6.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.12
  coverage:
    artifact_dirs: 11
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 60.7
    operational_transparency: 0.0
  previous_composite: 5.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adni/adni-2026-12-08T091203.png
security:
- kind: domain-security
  name: Adni Domain Security
  slug: adni-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: adni
tags:
- Healthcare
- Networking
- Platform
- Careers
- Startups
website: https://www.adni.co/
---
