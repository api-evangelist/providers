---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server (streamable HTTP) that connects an AI agent to Mitigant: browse attack actions and multi-step scenarios, look up attacks by threat actor or adversary tool, launch '
  name: Mitigant MCP Server
  slug: mitigant-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/mitigant-io/plans/mitigant-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mitigant-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mitigant-io/changelog/mitigant-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mitigant-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/mitigant-io/conventions/mitigant-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mitigant-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/mitigant-io/sandbox/mitigant-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mitigant-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/mitigant-io/authentication/mitigant-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mitigant-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/mitigant-io/conformance/mitigant-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mitigant-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/mitigant-io/hosts/mitigant-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mitigant-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/mitigant-io/integrations/mitigant-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mitigant-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mitigant-io/vendors/mitigant-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mitigant-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mitigant-io/security/mitigant-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mitigant-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mitigant.io/
- group: company
  title: ''
  type: Blog
  url: https://mitigant.io/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://mitigant.io/en/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mitigant.io/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mitigant.io/en/terms-and-conditions
- group: start
  title: ''
  type: SignUp
  url: https://mitigant.io/en/sign-up
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mitigant
- group: docs
  title: ''
  type: Documentation
  url: https://mitigant.io/en/mcp
- group: operate
  title: ''
  type: ChangeLog
  url: https://mitigant.io/en/category/feature-release
- group: operate
  title: ''
  type: Contact
  url: https://mitigant.io/en/contact
- group: operate
  title: ''
  type: FAQ
  url: https://mitigant.io/en/faq
- group: company
  title: ''
  type: Newsroom
  url: https://mitigant.io/en/newsroom
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://mitigant.io/en/privacy
created: '2026-12-25'
description: 'Mitigant (Mitigant GmbH, Potsdam, Germany) is a cloud security platform for agentic adversary emulation: it runs real, automatically cleaned-up cloud attacks mapped to MITRE ATT&CK against AWS, Azure and GCP accounts to validate detection and response, alongside Cloud Security Posture Management and Kubernetes Security Posture Management. Its remote MCP server lets AI agents such as Claude Code and Kiro browse the attack catalog, launch attacks and scenarios, check clean-up status and read attack evidence with a Mitigant API key.'
image: https://cdn.prod.website-files.com/65bf9241dbf593a97ed0c103/662f8ec9efad7ebd34d9d704_general-preview.webp
layout: provider
mcp_servers:
- description: Run real, automatically-cleaned-up cloud attacks against AWS, Azure, and GCP to test your defenses, and see what your logging recorded about each one.
  name: Mitigant MCP Server
  slug: mitigant-mcp-server
modified: '2026-12-25'
name: Mitigant
nav: Providers
network: true
overview: 'Mitigant is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud Security, Adversary Emulation, Security Testing, and MCP.


  Mitigant''s developer surface includes changelog, sandbox, authentication, engineering blog, pricing, signup flow, documentation, and 16 more developer resources.'
plans:
- name: Mitigant Plans Pricing
  plan_count: 3
  slug: mitigant-io-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Mitigant Rate Limits
  slug: mitigant-io-rate-limits
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    base: 30.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.46
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 70.0
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Mitigant Authentication
  slug: mitigant-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Mitigant Domain Security
  slug: mitigant-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Mitigant Trust Center
  slug: mitigant-io-trust-center
  summary_line: trust center published
slug: mitigant-io
tags:
- Company
- Cloud Security
- Adversary Emulation
- Security Testing
- MCP
- CSPM
- Kubernetes Security
- MITRE ATT&CK
website: https://mitigant.io/
---
