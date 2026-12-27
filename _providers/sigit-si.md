---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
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
    mcp_server: verified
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
  score: 29.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: siGit platform API documented at the reference page.
  name: siGit API
  slug: sigit-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/sigit-si/mcp/sigit-si-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/sigit-si-hosted-mcp.yml
- group: build
  href: https://artifacts.apis.io/sigit-si/cli/sigit-si-cli.yml
  title: ''
  type: CLI
  url: cli/sigit-si-cli.yml
- group: operate
  href: https://artifacts.apis.io/sigit-si/changelog/sigit-si-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sigit-si-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.sigit.si/
- group: other
  href: https://artifacts.apis.io/sigit-si/hosts/sigit-si-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sigit-si-hosts.yml
- group: build
  href: https://artifacts.apis.io/sigit-si/packages/sigit-si-packages.yml
  title: ''
  type: SDKs
  url: packages/sigit-si-packages.yml
- group: build
  href: https://artifacts.apis.io/sigit-si/packages/sigit-si-packages.yml
  title: ''
  type: Packages
  url: packages/sigit-si-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://sigit.si/changelog
- group: auth
  href: https://artifacts.apis.io/sigit-si/security/sigit-si-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sigit-si-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sigit-si/security/sigit-si-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sigit-si-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sigit.si/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sigit.si/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sigit.si/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sigit.si/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getsigit
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sigit.si/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sigit.si/privacy
- group: commercial
  href: https://artifacts.apis.io/sigit-si/terms/sigit-si-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sigit-si-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sigit-si/privacy/sigit-si-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sigit-si-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sigit-si/eligibility/sigit-si-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sigit-si-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sigit-si/ai-preferences/sigit-si-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sigit-si-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sigit-si/data-license/sigit-si-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sigit-si-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getsigit/sigit
coverage:
  checked: '2026-10-30'
  detail: Documentation at https://docs.sigit.si/reference is accessible but provides no machine‑readable API contract.
  evidence:
  - status: 200
    url: https://docs.sigit.si/reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: siGit is a Git hosting platform for the AI era, offering versioned repositories and open‑weights model storage with full model cards and LFS‑backed files. It provides a unified UI where code and large AI models coexist, enabling developers to manage source code and massive model weights side‑by‑side. The platform exposes an Agent Client Protocol that lets AI coding agents interact directly with repositories, simplifying integration of AI workflows into standard development pipelines.
image: https://sigit.si/icon.png
layout: provider
modified: '2026-10-30'
name: sigit-si
nav: Providers
network: true
overview: 'sigit-si is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Git Hosting, Artificial Intelligence, Version Control, and Model Storage.


  sigit-si''s developer surface includes CLI, changelog, documentation, API reference, getting-started guide, and 18 more developer resources.'
random_paper: 9
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 15.1
      score: 11.2
      weight: 0.15
    base: 27.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.93
  coverage:
    artifact_dirs: 25
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 50.5
    discoverability: 60.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.9
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sigit-si/sigit-si-2026-11-03T143154.png
security:
- kind: authentication
  name: sigit-si Authentication
  slug: sigit-si-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: sigit-si Domain Security
  slug: sigit-si-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: sigit-si Trust Center
  slug: sigit-si-trust-center
  summary_line: trust center published
slug: sigit-si
tags:
- Company
- Git Hosting
- Artificial Intelligence
- Version Control
- Model Storage
- Open Source
website: https://sigit.si/
---
