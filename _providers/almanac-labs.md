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
  band: agent-aware
  dimensions:
    agent_card: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Almanac API V1 (private beta) for programmatic access to an Almanac workspace — import and move files and folders, view users and groups, read and update document properties, manage document access, a
  name: Almanac API
  slug: almanac-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://almanac.io/security
- group: agent
  href: https://artifacts.apis.io/almanac-labs/llms/almanac-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/almanac-labs-llms.txt
- group: auth
  href: https://artifacts.apis.io/almanac-labs/security/almanac-labs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/almanac-labs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/almanac-labs/security/almanac-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/almanac-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://almanac.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.almanac.io/for/developers
- group: docs
  title: ''
  type: Documentation
  url: https://help.almanac.io/for/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://help.almanac.io
- group: operate
  title: ''
  type: Support
  url: https://help.almanac.io
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.almanac.io
- group: company
  title: ''
  type: Blog
  url: https://almanac.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://get.almanac.io/changelog/introducing-the-almanac-api
- group: build
  title: ''
  type: Integrations
  url: https://almanac.io/integrations
- group: commercial
  title: ''
  type: Pricing
  url: https://almanac.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.almanac.io
- group: start
  title: ''
  type: Login
  url: https://app.almanac.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://almanac.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://almanac.io/privacy-policy
- group: other
  href: https://artifacts.apis.io/almanac-labs/compliance/almanac-labs-compliance.yml
  title: ''
  type: Attestations
  url: compliance/almanac-labs-compliance.yml
created: '2026-07-17'
description: Almanac Labs, Inc. builds Almanac, an enterprise wiki and async collaboration platform that consolidates a team's scattered documents into a single, organized source of truth. Almanac combines fast document editing, wikis, version control, approvals, and workflow/task management to replace tools like Confluence, Notion, and Asana, and it publishes company handbooks and community-powered documentation. The Almanac API (V1, private beta) lets workspaces import and move files and folders, view users and groups, read and update document properties, manage who has access to documents, and access and update metadata for documents and folders. Almanac integrates with Slack, Figma, Loom, and GitHub, and is backed by General Catalyst. This profile was enriched by the API Evangelist pipeline from Almanac's public surface.
image: https://cdn.prod.website-files.com/5f46d1d4db469a4b6dfa3924/64c827989dcce24965eaf8ce_Frame%208827.png
layout: provider
modified: '2026-07-17'
name: Almanac Labs
nav: Providers
network: true
overview: 'Almanac Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Documentation, Knowledge Management, and Collaboration.


  Almanac Labs'' developer surface includes documentation, getting-started guide, support, engineering blog, changelog, pricing, signup flow, and 12 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 19.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.91
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 33.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 19.8
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 18.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/almanac-labs/almanac-labs-2026-07-25T195738.png
security:
- kind: domain-security
  name: Almanac Labs Domain Security
  slug: almanac-labs-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Almanac Labs Trust Center
  slug: almanac-labs-trust-center
  summary_line: SOC 2, HIPAA
slug: almanac-labs
tags:
- Company
- Enterprise
- Documentation
- Knowledge Management
- Collaboration
- Wiki
- Productivity
- Workflows
website: https://almanac.io
---
