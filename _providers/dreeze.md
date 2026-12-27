---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Dreeze states that everything in the product is available through a public API, including triggering backups and running recoveries, so teams can wire protection and recovery into their pipelines or r
  name: Dreeze API
  slug: dreeze-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/dreeze/authentication/dreeze-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dreeze-authentication.yml
- group: design
  href: https://artifacts.apis.io/dreeze/lifecycle/dreeze-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dreeze-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dreeze/conformance/dreeze-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dreeze-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dreeze/llms/dreeze-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dreeze-llms.txt
- group: other
  href: https://artifacts.apis.io/dreeze/a2a/dreeze-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/dreeze-a2a.yml
- group: agent
  href: https://artifacts.apis.io/dreeze/well-known/dreeze-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dreeze-well-known.yml
- group: other
  href: https://artifacts.apis.io/dreeze/hosts/dreeze-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dreeze-hosts.yml
- group: build
  href: https://artifacts.apis.io/dreeze/integrations/dreeze-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dreeze-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dreeze/vendors/dreeze-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dreeze-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.dreeze.com/guides/
- group: auth
  href: https://artifacts.apis.io/dreeze/security/dreeze-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dreeze-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dreeze.com/
- group: company
  title: ''
  type: Blog
  url: https://www.dreeze.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.dreeze.com/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dreeze.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dreeze.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dreeze.com/privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://careers.dreeze.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dreeze/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Dreeze-Inc
- group: other
  title: ''
  type: X
  url: https://x.com/Dreeze_Inc
created: '2026-12-15'
description: Dreeze provides cloud backup and recovery for AWS and Azure. Its Application Revival platform continuously discovers and maps every cloud resource and dependency to the application it serves, keeps immutable vaulted backups of both data and configuration, orchestrates whole-application recovery after a cyber attack or an AI agent's mistake, and lets teams test recoverability without disrupting production. Dreeze was founded by Ziv and Oded Kedem (previously of Kashya and Zerto) and is backed by Bessemer Venture Partners, Norwest and Claltech.
image: https://www.dreeze.com/wp-content/uploads/2026/11/social-preview.png
layout: provider
modified: '2026-12-15'
name: Dreeze
nav: Providers
network: true
overview: 'Dreeze is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud Backup, Disaster Recovery, Cyber Recovery, and Amazon Web Services.


  Dreeze''s developer surface includes authentication, documentation, engineering blog, support, YouTube channel, and 16 more developer resources.'
plans:
- name: Dreeze Plans Pricing
  plan_count: 0
  slug: dreeze-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Dreeze Rate Limits
  slug: dreeze-rate-limits
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 15.1
      score: 21.8
      weight: 0.15
    base: 17.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.27
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.2
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Dreeze Authentication
  slug: dreeze-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Dreeze Domain Security
  slug: dreeze-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dreeze
tags:
- Company
- Cloud Backup
- Disaster Recovery
- Cyber Recovery
- Amazon Web Services
- Microsoft Azure
- Cloud Infrastructure
- Data Protection
website: https://www.dreeze.com/
---
