---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Threshold-key Auth Network nodes that issue and recover key shares anchored to OAuth/social/passkey identity providers. Accessed primarily through the Web3Auth client SDK rather than as a developer-fa
  name: Web3Auth Auth Network
  slug: auth-network
- description: Backend REST endpoints used by the Web3Auth dashboard to manage projects, verifiers, custom auth, and analytics. Available to project administrators.
  name: Web3Auth Dashboard / Verifier API
  slug: dashboard-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/web3auth/security/web3auth-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/web3auth-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/web3auth/security/web3auth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/web3auth-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/web3auth
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/web3auth
- group: company
  title: ''
  type: Website
  url: https://web3auth.io/
- group: commercial
  href: https://artifacts.apis.io/web3auth/plans/web3auth-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/web3auth-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/web3auth/rate-limits/web3auth-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/web3auth-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/web3auth/finops/web3auth-finops.yml
  title: ''
  type: FinOps
  url: finops/web3auth-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://web3auth.io/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://blog.web3auth.io/rss/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/web3auth/skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/web3auth/web3auth-mcp
created: '2026-05-08'
description: Web3Auth (now MetaMask Embedded Wallets) is a non-custodial threshold-key wallet and authentication platform. It provides client SDKs (Web, React, Vue, iOS, Android, Flutter, React Native, Unity, Unreal, Node.js) and a backend Auth Network for OAuth-anchored MPC key shares. Public HTTP surface is limited and SDK-first.
finops:
- has_sources: true
  method: generated
  name: Web3Auth Finops
  primary_unit: ''
  service_category: Web3
  slug: web3auth-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/web3auth.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.web3auth.io over HTTP; 5 tools listed.
  name: Web3Auth MCP Server
  slug: web3auth
modified: '2026-05-08'
name: Web3Auth
nav: Providers
network: true
overview: 'Web3Auth is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Web3, Wallets, Authentication, MPC, and Embedded Wallets.


  Web3Auth''s developer surface includes engineering blog and 11 more developer resources.'
plans:
- name: Web3Auth Plans Pricing
  plan_count: 4
  slug: web3auth-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 1
  name: Web3Auth Rate Limits
  slug: web3auth-rate-limits
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 19.5
      score: 6.3
      weight: 0.15
    base: 14.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.9
  coverage:
    artifact_dirs: 11
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 12.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/web3auth/web3auth-2026-06-20T201326.png
security:
- kind: domain-security
  name: Web3Auth Domain Security
  slug: web3auth-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Web3Auth Trust Center
  slug: web3auth-trust-center
  summary_line: SOC 2, GDPR
slug: web3auth
tags:
- Web3
- Wallets
- Authentication
- MPC
- Embedded Wallets
website: https://web3auth.io/
---
