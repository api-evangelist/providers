---
access_model:
  confidence: high
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  title: ''
  type: Security
  url: https://github.com/enckequity/teamshift/blob/main/SECURITY.md
- group: docs
  title: ''
  type: Documentation
  url: https://teamshift.io/guides
- group: commercial
  href: https://artifacts.apis.io/teamshift-io/plans/teamshift-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/teamshift-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/teamshift-io/changelog/teamshift-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/teamshift-io-changelog.yml
- group: start
  href: https://artifacts.apis.io/teamshift-io/sandbox/teamshift-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/teamshift-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/teamshift-io/authentication/teamshift-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/teamshift-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/teamshift-io/llms/teamshift-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/teamshift-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/teamshift-io/well-known/teamshift-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/teamshift-io-security.txt
- group: agent
  href: https://artifacts.apis.io/teamshift-io/well-known/teamshift-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/teamshift-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/teamshift-io/hosts/teamshift-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/teamshift-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/teamshift-io/vendors/teamshift-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/teamshift-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/teamshift-io/packages/teamshift-io-packages.yml
  title: ''
  type: SDKs
  url: packages/teamshift-io-packages.yml
- group: build
  href: https://artifacts.apis.io/teamshift-io/packages/teamshift-io-packages.yml
  title: ''
  type: Packages
  url: packages/teamshift-io-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://teamshift.io/trust
- group: other
  title: ''
  type: Leadership
  url: https://teamshift.io/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://teamshift.io/whats-new
- group: start
  title: ''
  type: GettingStarted
  url: https://teamshift.io/guides/website-ai-receptionist-local-service
- group: auth
  href: https://artifacts.apis.io/teamshift-io/security/teamshift-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/teamshift-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/teamshift-io/security/teamshift-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teamshift-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://teamshift.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://teamshift.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://teamshift.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://teamshift.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://teamshift.io/help
coverage:
  checked: '2026-11-25'
  detail: Documentation pages are HTML only and no OpenAPI/AsyncAPI/GraphQL spec could be found.
  evidence:
  - status: 200
    url: https://teamshift.io/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: TeamShift provides a text‑message based automation platform that lets businesses delegate routine tasks to an AI‑assisted workflow. Users can text a job request—such as chasing overdue invoices, booking appointments, or gathering quotes—and the service drafts communications, obtains information, and seeks approval before any action is taken. The platform operates on a pay‑for‑usage model with no seat fees, offering credit packs and spending limits to control costs. It supports multiple team roles, integrates with common tools, and emphasizes privacy and consent, ensuring no messages are sent without explicit user approval.
image: https://teamshift.io/og-image.png?v=20261123
layout: provider
modified: '2026-11-25'
name: TeamShift
nav: Providers
network: true
overview: 'TeamShift is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automation, Text Messaging, Artificial Intelligence, and Workflows.


  TeamShift''s developer surface includes documentation, changelog, sandbox, authentication, getting-started guide, pricing, support, and 17 more developer resources.'
plans:
- name: TeamShift Plans Pricing
  plan_count: 9
  slug: teamshift-io-plans-pricing
random_paper: 26
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 30.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.74
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 67.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TeamShift Authentication
  slug: teamshift-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TeamShift Domain Security
  slug: teamshift-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TeamShift Vulnerability Disclosure
  slug: teamshift-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: teamshift-io
tags:
- Company
- Automation
- Text Messaging
- Artificial Intelligence
- Workflows
website: https://teamshift.io/
---
