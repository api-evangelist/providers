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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Files.com provides a REST API for file orchestration and automation.
  name: Files.com API
  slug: files-com-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/files/well-known/files-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/files-status-security.txt
- group: auth
  title: ''
  type: Compliance
  url: https://www.files.com/compliance
- group: agent
  href: https://artifacts.apis.io/files/llms/files-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/files-llms.txt
- group: agent
  href: https://artifacts.apis.io/files/well-known/files-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/files-well-known.yml
- group: other
  href: https://artifacts.apis.io/files/hosts/files-hosts.yml
  title: ''
  type: Hosts
  url: hosts/files-hosts.yml
- group: other
  href: https://artifacts.apis.io/files/vendors/files-vendors.yml
  title: ''
  type: Vendors
  url: vendors/files-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.files.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://www.files.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.files.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.files.com/legal/privacy
- group: other
  title: ''
  type: Leadership
  url: https://www.files.com/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Files-com
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.files.com/whats-new
- group: start
  title: ''
  type: GettingStarted
  url: https://www.files.com/five-days-to-onboarding
- group: auth
  href: https://artifacts.apis.io/files/security/files-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/files-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/files/security/files-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/files-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://files.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.files.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.files.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.files.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.files.com/signup
- group: commercial
  href: https://artifacts.apis.io/files/terms/files-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/files-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/files/privacy/files-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/files-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/files/compliance/files-compliance.yml
  title: ''
  type: Attestations
  url: compliance/files-compliance.yml
- group: other
  href: https://artifacts.apis.io/files/eligibility/files-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/files-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/files/ai-preferences/files-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/files-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/files/data-license/files-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/files-data-license.yml
coverage:
  checked: '2026-10-20'
  detail: API requires an API key, returning an authentication error.
  evidence:
  - status: 200
    url: https://api.files.com/v1/openapi.json
  reason: partner-login
  state: gated
created: '2026-10-20'
description: Files.com provides a secure, cloud‑based managed file transfer (MFT) platform that enables businesses to move, store, and share files across a variety of protocols and integrations. The service offers features such as SFTP, FTP, AS2, automation workflows, granular permissions, audit logging, and compliance tools, serving over 4,000 organizations worldwide. Its web‑based interface and API allow for seamless integration with cloud storage providers, enterprise applications, and custom workflows, positioning Files.com as a comprehensive solution for modern file orchestration and secure data exchange.
image: https://www.files.com/opengraph-image?2bd704c175272096
layout: provider
modified: '2026-10-20'
name: Files.com
nav: Providers
network: true
overview: 'Files.com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, File Transfer, Cloud Storage, Automation, and Security.


  Files.com''s developer surface includes support, changelog, getting-started guide, documentation, pricing, engineering blog, signup flow, and 20 more developer resources.'
random_paper: 11
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 32.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.49
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 76.8
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/files/files-2026-11-03T132003.png
security:
- kind: domain-security
  name: Files.com Domain Security
  slug: files-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Files.com Trust Center
  slug: files-trust-center
  summary_line: SOC 2, HIPAA, FedRAMP, GDPR
slug: files
tags:
- Company
- File Transfer
- Cloud Storage
- Automation
- Security
website: https://files.com/
---
