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
    dynamic_client_registration: true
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Rising Team provides AI‑driven platform APIs for integration, documented at the Solutions page.
  name: Rising Team API
  slug: rising-team-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://risingteam.com/security
- group: design
  href: https://artifacts.apis.io/rising-team/conformance/rising-team-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rising-team-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rising-team/llms/rising-team-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rising-team-llms.txt
- group: agent
  href: https://artifacts.apis.io/rising-team/well-known/rising-team-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rising-team-well-known.yml
- group: other
  href: https://artifacts.apis.io/rising-team/hosts/rising-team-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rising-team-hosts.yml
- group: other
  href: https://artifacts.apis.io/rising-team/vendors/rising-team-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rising-team-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://risingteam.com/security
- group: commercial
  title: ''
  type: Pricing
  url: https://risingteam.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://risingteam.com/newsroom/jumbo-kits
- group: auth
  href: https://artifacts.apis.io/rising-team/security/rising-team-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rising-team-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/rising-team/security/rising-team-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rising-team-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rising-team/security/rising-team-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rising-team-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://risingteam.com/
- group: company
  title: ''
  type: About
  url: https://risingteam.com/about
- group: company
  title: ''
  type: Blog
  url: https://risingteam.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://risingteam.com/solutions
- group: operate
  title: ''
  type: Support
  url: https://risingteam.com/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://status.risingteam.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://risingteam.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://risingteam.com/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.risingteam.com/mcp
  - status: 200
    url: https://risingteam.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: partner-login
  state: gated
created: '2026-12-20'
description: Rising Team provides an AI‑driven platform that helps organizations drive behavior change at scale. Their solution combines personalized AI upskilling, coaching, and team‑building sessions to embed AI skills, improve leadership, and increase employee engagement. The platform integrates with tools like Slack, Microsoft Teams, Google Workspace, and major AI models, offering role‑play coaching, manager development, and change‑management programs to ensure AI adoption and cultural transformation across enterprises.
image: https://risingteam.com/assets/images/og-share-dark-purple.png
layout: provider
modified: '2026-12-20'
name: Rising Team
nav: Providers
network: true
overview: 'Rising Team is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Coaching, Employee Engagement, Leadership Development, and Change Management.


  Rising Team''s developer surface includes pricing, engineering blog, documentation, support, and 16 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.02
      facet: regulatory
      mean: 15.1
      score: 35.2
      weight: 0.15
    base: 22.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.82
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rising Team Domain Security
  slug: rising-team-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rising Team Vulnerability Disclosure
  slug: rising-team-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Rising Team Trust Center
  slug: rising-team-trust-center
  summary_line: SOC 2, GDPR
slug: rising-team
tags:
- Artificial Intelligence
- Coaching
- Employee Engagement
- Leadership Development
- Change Management
website: https://risingteam.com/
---
