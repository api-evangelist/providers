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
  href: https://artifacts.apis.io/privoro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/privoro/hosts/privoro-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/privoro-hosts.yml
- group: other
  href: https://artifacts.apis.io/privoro/vendors/privoro-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/privoro-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blog.privoro.com/hubfs/Privoro_November2022/PDFs/Terms_of_Use.pdf
- group: operate
  title: ''
  type: Support
  url: https://privoro.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privoro.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://privoro.com/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://privoro.com/team
- group: company
  title: ''
  type: Blog
  url: https://blog.privoro.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/privoro
- group: auth
  href: https://artifacts.apis.io/privoro/security/privoro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/privoro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://privoro.com/
coverage:
  checked: '2026-12-20'
  detail: Privoro's website provides product information but no public developer documentation or API specifications.
  evidence:
  - status: 200
    url: https://privoro.com
  reason: no-developer-program
  state: none
created: '2026-12-19'
description: Privoro offers phone-independent, hardware-based security solutions that enable government and enterprise smartphone users to mitigate surveillance and tracking risks on commercial mobile devices. Their platform provides anti-surveillance capabilities, secure communications, and device hardening to protect sensitive information from adversarial actors.
image: http://static1.squarespace.com/static/6583594733307533246e537a/t/66295a25c9fc5d79c4b3a860/1713986085380/og_logo2x.png?format=1500w
layout: provider
modified: '2026-12-19'
name: Privoro
nav: Providers
network: true
overview: 'Privoro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Mobile Security, Anti-Surveillance, Government, Enterprise, and Privacy.


  Privoro''s developer surface includes support, engineering blog, and 10 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 13.3
      score: 11.9
      weight: 0.15
    base: 11.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.65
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
    developer_ergonomics: 13.3
    discoverability: 51.8
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Privoro Domain Security
  slug: privoro-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: privoro
tags:
- Mobile Security
- Anti-Surveillance
- Government
- Enterprise
- Privacy
website: https://privoro.com/
---
