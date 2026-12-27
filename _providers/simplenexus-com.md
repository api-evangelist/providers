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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/simplenexus-com/llms/simplenexus-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simplenexus-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/simplenexus-com/well-known/simplenexus-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/simplenexus-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/simplenexus-com/hosts/simplenexus-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/simplenexus-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/simplenexus-com/vendors/simplenexus-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/simplenexus-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SimpleNexus
- group: auth
  href: https://artifacts.apis.io/simplenexus-com/security/simplenexus-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simplenexus-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://simplenexus.com/sn/
- group: other
  title: ''
  type: Acquirer
  url: https://www.ncino.com/mortgage/us
- group: company
  title: ''
  type: LegacyHomepage
  url: https://simplenexus.com/
- group: start
  title: ''
  type: Login
  url: https://simplenexus.com/login
coverage:
  checked: '2026-12-23'
  detail: 'SimpleNexus no longer operates under its own name: simplenexus.com redirects to www.ncino.com/mortgage/us, which serves support for "existing Mortgage software (formerly SimpleNexus)", and its API now ships as the nCino Mortgage API under the ncino record.'
  evidence:
  - status: 302
    url: https://simplenexus.com/
  - status: 200
    url: https://www.ncino.com/mortgage/us
  - status: 200
    url: https://developer.ncinomortgage.com/mortgage/docs/mcp-connectors
  reason: defunct
  state: none
created: '2026-12-23'
description: SimpleNexus was a Utah-based mobile-first mortgage point-of-sale and loan-officer platform, backed by Insight Partners, that was acquired by nCino and now operates as nCino Mortgage (the nCino Mortgage Suite). simplenexus.com redirects to nCino's mortgage page, which describes its support line as being for "existing Mortgage software (formerly SimpleNexus)", and the former SimpleNexus developer API is published as the nCino Mortgage API at developer.ncinomortgage.com, cataloged under the ncino provider record.
image: https://images.ctfassets.net/ze344jjyx19q/5poqd8AnYM28IW0AYhg3wg/790aa66ebfb4caaf449d4546045f65b2/mortgage-us-advisor-doc-validation-hero.png?fm=webp
layout: provider
modified: '2026-12-23'
name: SimpleNexus
nav: Providers
network: true
overview: SimpleNexus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mortgage, Lending, Fintech, and Point-of-Sale.
random_paper: 17
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 8.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.35
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SimpleNexus Domain Security
  slug: simplenexus-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: simplenexus-com
tags:
- Company
- Mortgage
- Lending
- Fintech
- Point-of-Sale
- Acquired
website: https://simplenexus.com/sn/
---
