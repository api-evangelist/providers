---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Archon''s NodeJS SDK (@archon-inc/sdk on npm) gives developers compliant implementations of authentication/sessions, access control, logging and configuration for government (FedRAMP) workloads. It is '
  name: Archon SDK for Government
  slug: archon-sdk-for-government
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/archon/plans/archon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/archon-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/archon/cli/archon-cli.yml
  title: ''
  type: CLI
  url: cli/archon-cli.yml
- group: design
  href: https://artifacts.apis.io/archon/conventions/archon-conventions.yml
  title: ''
  type: Conventions
  url: conventions/archon-conventions.yml
- group: start
  href: https://artifacts.apis.io/archon/sandbox/archon-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/archon-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/archon/authentication/archon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/archon-authentication.yml
- group: design
  href: https://artifacts.apis.io/archon/lifecycle/archon-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/archon-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/archon/conformance/archon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/archon-conformance.yml
- group: other
  href: https://artifacts.apis.io/archon/hosts/archon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/archon-hosts.yml
- group: other
  href: https://artifacts.apis.io/archon/vendors/archon-vendors.yml
  title: ''
  type: Vendors
  url: vendors/archon-vendors.yml
- group: build
  href: https://artifacts.apis.io/archon/packages/archon-packages.yml
  title: ''
  type: SDKs
  url: packages/archon-packages.yml
- group: build
  href: https://artifacts.apis.io/archon/packages/archon-packages.yml
  title: ''
  type: Packages
  url: packages/archon-packages.yml
- group: auth
  href: https://artifacts.apis.io/archon/security/archon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/archon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://archon.inc
- group: docs
  title: ''
  type: Documentation
  url: https://archon.inc/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://archon.inc/docs/Getting%20Started/Quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://archon.inc/sdk/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getarchon/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/archoninc
created: '2026-12-09'
description: Archon (Archon Technologies Inc., Y Combinator W25, San Francisco) helps software companies sell to the U.S. government by automating federal software compliance, chiefly FedRAMP authorization. Its free-to-integrate NodeJS SDK (@archon-inc/sdk) supplies compliant-out-of-the-box implementations of the security controls government buyers require, including authentication, access control, logging and configuration via an archon.yaml file, alongside a CLI and an admin panel for development, and Archon then helps prepare the security package for audit and authorization.
image: https://archon.inc/archon-og.png
layout: provider
modified: '2026-12-09'
name: Archon
nav: Providers
network: true
overview: 'Archon is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compliance, FedRAMP, GovTech, and Cybersecurity.


  Archon''s developer surface includes CLI, sandbox, authentication, documentation, getting-started guide, API reference, and 12 more developer resources.'
plans:
- name: Archon Plans Pricing
  plan_count: 4
  slug: archon-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Archon Rate Limits
  slug: archon-rate-limits
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 13.3
      score: 13.0
      weight: 0.15
    base: 23.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.33
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Archon Authentication
  slug: archon-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Archon Domain Security
  slug: archon-domain-security
  summary_line: DNSSEC · DMARC
slug: archon
tags:
- Company
- Compliance
- FedRAMP
- GovTech
- Cybersecurity
- Government
- SDK
website: https://archon.inc
---
