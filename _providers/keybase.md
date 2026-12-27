---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 8.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Keybase public HTTP JSON API (v1.0). Read-oriented endpoints for user lookup and discovery by social proof, PGP public-key fetch, Merkle-tree root and block retrieval for verification, and the salt/lo
  name: Keybase API
  slug: keybase-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.keybase.io/
- group: other
  title: Zoom
  type: ParentCompany
  url: https://apis.io/providers/zoom/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://keybase.io/docs
- group: docs
  title: ''
  type: Documentation
  url: https://keybase.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://keybase.io/docs/api/1.0
- group: company
  title: ''
  type: Blog
  url: https://keybase.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/keybase
- group: operate
  title: ''
  type: Support
  url: https://keybase.io/docs/bug_reporting
- group: auth
  title: ''
  type: Security
  url: https://keybase.io/docs/secadv
- group: build
  href: https://artifacts.apis.io/keybase/packages/keybase-packages.yml
  title: ''
  type: Packages
  url: packages/keybase-packages.yml
- group: build
  href: https://artifacts.apis.io/keybase/packages/keybase-packages.yml
  title: ''
  type: SDKs
  url: packages/keybase-packages.yml
- group: build
  href: https://artifacts.apis.io/keybase/cli/keybase-cli.yml
  title: ''
  type: CLI
  url: cli/keybase-cli.yml
- group: agent
  href: https://artifacts.apis.io/keybase/llms/keybase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keybase-llms.txt
- group: auth
  href: https://artifacts.apis.io/keybase/security/keybase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keybase-domain-security.yml
created: '2026-07-17'
description: Keybase is an end-to-end encrypted messaging, file-sharing, and key-directory platform built on public-key cryptography, founded by Chris Coyne and Max Krohn and acquired by Zoom in 2020. It maps human-readable usernames to public keys and cryptographically verifiable social-identity proofs (Twitter, GitHub, Reddit, Hacker News, personal domains, and cryptocurrency addresses), and provides encrypted chat, teams, KBFS encrypted filesystem, git, and a wallet. Keybase exposes a public read-oriented HTTP JSON API (version 1.0) at keybase.io/_/api/1.0 for user lookup, PGP key fetch, Merkle-tree verification, and session/signature auth, plus officially supported chat-bot SDKs for Node.js, Python, and Go that script the local keybase client and CLI.
image: https://keybase.io/images/icons/icon-keybase-logo-48.png
layout: provider
modified: '2026-07-20'
name: Keybase
nav: Providers
network: true
overview: 'Keybase is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Encryption, Cryptography, and Identity.


  Keybase''s developer surface includes documentation, API reference, engineering blog, support, CLI, and 9 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    base: 22.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.92
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 22.9
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/keybase/keybase-2026-07-25T223641.png
security:
- kind: authentication
  name: Keybase Authentication
  slug: keybase-authentication
  summary_line: session-token/signature-based · 2 schemes
- kind: domain-security
  name: Keybase Domain Security
  slug: keybase-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: Verify a Keybase identity
  slug: keybase-verify-identity
  url: https://artifacts.apis.io/keybase/skills/keybase-verify-identity.md
slug: keybase
tags:
- Company
- Security
- Encryption
- Cryptography
- Identity
- Messaging
- Key Management
- PGP
- Developer Tools
website: https://www.keybase.io/
---
