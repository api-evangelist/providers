---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Hosted remote MCP server (Streamable HTTP) giving AI apps one connection to the Gmail and Microsoft Outlook inboxes and meeting notes in a Scape account: search email across inboxes, read meeting note'
  name: Scape MCP
  slug: scape-mcp
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/scape-app/plans/scape-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scape-app-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/scape-app/changelog/scape-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/scape-app-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.scape.app/
- group: auth
  href: https://artifacts.apis.io/scape-app/authentication/scape-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scape-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/scape-app/conformance/scape-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scape-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scape-app/llms/scape-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scape-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/scape-app/well-known/scape-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scape-app-security.txt
- group: agent
  href: https://artifacts.apis.io/scape-app/well-known/scape-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scape-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/scape-app/hosts/scape-app-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/scape-app-hosts.yml
- group: build
  href: https://artifacts.apis.io/scape-app/integrations/scape-app-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/scape-app-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/scape-app/vendors/scape-app-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/scape-app-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://scape.app
- group: docs
  title: ''
  type: Documentation
  url: https://scape.app/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://scape.app/download
- group: company
  title: ''
  type: Blog
  url: https://scape.app/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://scape.app/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://scape.app/pricing
- group: start
  title: ''
  type: Login
  url: https://scape.app/login
- group: operate
  title: ''
  type: Support
  url: https://scape.app/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scape.app/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scape.app/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scape-app
- group: auth
  title: ''
  type: Security
  url: https://scape.app/security
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.scape.app/subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://scape.app/security
- group: operate
  title: ''
  type: IncidentNotification
  url: https://scape.app/legal/dpa
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://scape.app/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://scape.app/privacy-policy
- group: other
  title: ''
  type: ExitAssistance
  url: https://scape.app/legal/dpa
- group: auth
  href: https://artifacts.apis.io/scape-app/security/scape-app-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/scape-app-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/scape-app/security/scape-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/scape-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/scape-app/security/scape-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scape-app-domain-security.yml
created: '2026-12-23'
description: Scape is an AI email client for Mac, Windows and iPhone that works on top of existing Gmail, Outlook and IMAP accounts, proactively drafting replies, surfacing what matters, recording and summarizing meetings, and running routines across connected apps. For developers and AI agents Scape hosts a remote Model Context Protocol (MCP) server that lets Claude, ChatGPT, Cursor, Codex and other MCP clients search Gmail and Outlook together, read Scape meeting notes and save drafts, authenticated with OAuth or a Scape-issued API key. Scape is SOC 2 Type II attested, ISO 27001 certified and hosts customer data in the EU. Backed by Y Combinator.
image: https://scape.app/favicon.ico
layout: provider
mcp_servers:
- description: Scape's hosted remote MCP server (Streamable HTTP) that gives an AI app one connection to the Gmail and Microsoft Outlook inboxes connected to a Scape account, plus Scape meeting notes - search email,
  name: Scape MCP
  slug: scape-mcp
modified: '2026-12-23'
name: Scape
nav: Providers
network: true
overview: 'Scape is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email, Artificial Intelligence, MCP, and Productivity.


  Scape''s developer surface includes changelog, authentication, documentation, getting-started guide, engineering blog, pricing, support, and 25 more developer resources.'
plans:
- name: Scape Plans Pricing
  plan_count: 3
  slug: scape-app-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Scape Rate Limits
  slug: scape-app-rate-limits
score:
  band: developing
  composite: 43.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.12
      facet: regulatory
      mean: 15.1
      score: 55.9
      weight: 0.15
    base: 37.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.32
  coverage:
    artifact_dirs: 13
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 55.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Scape Authentication
  slug: scape-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Scape Domain Security
  slug: scape-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Scape Vulnerability Disclosure
  slug: scape-app-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Scape Trust Center
  slug: scape-app-trust-center
  summary_line: SOC 2 Type II, ISO 27001, GDPR
slug: scape-app
tags:
- Company
- Email
- Artificial Intelligence
- MCP
- Productivity
- Meetings
- Calendar
website: https://scape.app
---
