---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Protocol Buffer and Connect-RPC definitions for the SplitSecure public APIs, published by SplitSecure in github.com/splitsecure/apis (MIT) as the source of truth for the wire format, with generated Go
  name: SplitSecure Connect-RPC API
  slug: splitsecure-connect-rpc-api
- description: Remote MCP server (Streamable HTTP) that lets an AI agent call SplitSecure tools as the user in each organization the user approves, signing in with OAuth. Anonymous initialize returns 401 with a prot
  name: SplitSecure MCP Server
  slug: splitsecure-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/splitsecure/rate-limits/splitsecure-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/splitsecure-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/splitsecure/plans/splitsecure-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/splitsecure-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/splitsecure/cli/splitsecure-cli.yml
  title: ''
  type: CLI
  url: cli/splitsecure-cli.yml
- group: operate
  href: https://artifacts.apis.io/splitsecure/changelog/splitsecure-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/splitsecure-changelog.yml
- group: design
  href: https://artifacts.apis.io/splitsecure/conventions/splitsecure-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/splitsecure-conventions.yml
- group: design
  href: https://artifacts.apis.io/splitsecure/conventions/splitsecure-conventions.yml
  title: ''
  type: Conventions
  url: conventions/splitsecure-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.splitsecure.com/
- group: auth
  href: https://artifacts.apis.io/splitsecure/authentication/splitsecure-authentication.yml
  title: ''
  type: Authentication
  url: authentication/splitsecure-authentication.yml
- group: design
  href: https://artifacts.apis.io/splitsecure/lifecycle/splitsecure-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/splitsecure-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/splitsecure/errors/splitsecure-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/splitsecure-error-codes.yml
- group: design
  href: https://artifacts.apis.io/splitsecure/conformance/splitsecure-conformance.yml
  title: ''
  type: Conformance
  url: conformance/splitsecure-conformance.yml
- group: agent
  href: https://artifacts.apis.io/splitsecure/llms/splitsecure-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/splitsecure-llms.txt
- group: auth
  href: https://artifacts.apis.io/splitsecure/well-known/splitsecure-splitsecure-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/splitsecure-splitsecure-security.txt
- group: auth
  href: https://artifacts.apis.io/splitsecure/well-known/splitsecure-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/splitsecure-security.txt
- group: agent
  href: https://artifacts.apis.io/splitsecure/well-known/splitsecure-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/splitsecure-well-known.yml
- group: other
  href: https://artifacts.apis.io/splitsecure/hosts/splitsecure-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/splitsecure-hosts.yml
- group: build
  href: https://artifacts.apis.io/splitsecure/integrations/splitsecure-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/splitsecure-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/splitsecure/vendors/splitsecure-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/splitsecure-vendors.yml
- group: build
  href: https://artifacts.apis.io/splitsecure/packages/splitsecure-packages.yml
  title: ''
  type: SDKs
  url: packages/splitsecure-packages.yml
- group: build
  href: https://artifacts.apis.io/splitsecure/packages/splitsecure-packages.yml
  title: ''
  type: Packages
  url: packages/splitsecure-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.splitsecure.com/reference/lexicon
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/splitsecure
- group: company
  title: ''
  type: Website
  url: https://www.splitsecure.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.splitsecure.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.splitsecure.com/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.splitsecure.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.splitsecure.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.splitsecure.com/support
- group: auth
  title: ''
  type: Security
  url: https://www.splitsecure.com/security
- group: start
  title: ''
  type: SignUp
  url: https://app.us.splitsecure.com/orgs/create
- group: start
  title: ''
  type: Login
  url: https://app.us.splitsecure.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.splitsecure.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.splitsecure.com/website-privacy-policy
- group: auth
  href: https://artifacts.apis.io/splitsecure/security/splitsecure-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/splitsecure-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/splitsecure/security/splitsecure-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/splitsecure-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/splitsecure/security/splitsecure-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/splitsecure-domain-security.yml
created: '2026-12-23'
description: SplitSecure is a privileged access security platform that removes standing credentials. It provides threshold-controlled access to accounts through attested enclaves, combining access control, just-in-time and zero-standing-privilege access, credential and secrets vaulting, multi-party approvals, auditing and recovery. It can act as a SAML 2.0 identity provider for cloud platforms, protects passkeys, certificate authorities, SSH certificates, signing keys, OpenPGP identities and crypto wallets, and ships a CLI plus CloudFormation and Terraform integrations. Backed by Cowboy Ventures.
image: https://framerusercontent.com/images/4l87XTCOTsN1g1HPdMGPbhNi8.png
layout: provider
modified: '2026-12-23'
name: SplitSecure
nav: Providers
network: true
overview: 'SplitSecure is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Privileged Access Management, Security, Identity, and Secrets Management.


  SplitSecure''s developer surface includes CLI, changelog, authentication, API reference, documentation, getting-started guide, engineering blog, and 29 more developer resources.'
plans:
- name: SplitSecure Plans Pricing
  plan_count: 3
  slug: splitsecure-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 2
  name: SplitSecure Rate Limits
  slug: splitsecure-rate-limits
score:
  band: developing
  composite: 53.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 50.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.89
  coverage:
    artifact_dirs: 20
    catalog_earned: 52.0
    catalog_earned_first_party: 20.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 28.6
    developer_ergonomics: 62.8
    discoverability: 76.7
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SplitSecure Authentication
  slug: splitsecure-authentication
  summary_line: 6 schemes
- kind: domain-security
  name: SplitSecure Domain Security
  slug: splitsecure-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SplitSecure Vulnerability Disclosure
  slug: splitsecure-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: SplitSecure Trust Center
  slug: splitsecure-trust-center
  summary_line: SOC 2, GDPR
slug: splitsecure
tags:
- Company
- Privileged Access Management
- Security
- Identity
- Secrets Management
- Just-In-Time Access
- Digital Asset Custody
website: https://www.splitsecure.com/
---
