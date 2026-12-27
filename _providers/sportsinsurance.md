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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/sportsinsurance/llms/sportsinsurance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sportsinsurance-llms.txt
- group: other
  href: https://artifacts.apis.io/sportsinsurance/hosts/sportsinsurance-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sportsinsurance-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sportsinsurance.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sportsinsurance.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SportsInsurance
- group: auth
  href: https://artifacts.apis.io/sportsinsurance/security/sportsinsurance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sportsinsurance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sportsinsurance.com/
coverage:
  checked: '2026-12-22'
  detail: The company provides insurance services and does not expose a public API.
  evidence:
  - status: 200
    url: https://sportsinsurance.com
  reason: not-a-software-company
  state: none
created: '2026-12-22'
description: Sports Insurance provides specialized insurance solutions for a wide range of sports activities, teams, leagues, clubs, and events. Their offerings include participant coverage, spectator protection, facility insurance, and specialized policies for skiing, snowboarding, and other athletic pursuits. The company emphasizes online, 24/7 access to quotes and policy management, catering to athletes, organizers, and sports facilities across the United States.
image: https://sportsinsurance.com/wp-content/uploads/2023/02/Asset-12@4x.png
layout: provider
modified: '2026-12-22'
name: Sports Insurance
nav: Providers
network: true
overview: Sports Insurance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Sports, Coverage, Participants, and Facilities.
random_paper: 11
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 16.6
      score: 7.7
      weight: 0.15
    base: 9.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.23
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 7.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sports Insurance Domain Security
  slug: sportsinsurance-domain-security
  summary_line: TLSv1.3
slug: sportsinsurance
tags:
- Insurance
- Sports
- Coverage
- Participants
- Facilities
website: https://sportsinsurance.com/
---
