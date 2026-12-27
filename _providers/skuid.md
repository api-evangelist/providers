---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.skuid.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.nintex.com/platforms/cloud-automation/app-development/?referrer=skuid — a different registrable domain (skuid.com -> nintex.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.skuid.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.skuid.com/latest/en/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.skuid.com/latest/en/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.skuid.com/latest/en/skuid/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.skuid.com/latest/en/skuid/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://community.nintex.com/
- group: company
  title: ''
  type: Blog
  url: https://www.nintex.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/skuid
- group: start
  title: ''
  type: SignUp
  url: https://www.nintex.com/request-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nintex.com/legal/website-and-community-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nintex.com/legal/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.skuid.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.skuid.com/latest/en/skuid/deprecated-features-api.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.nintex.com/en-US/platform/ReleaseNotes/SkuidSFX.htm
- group: build
  href: https://artifacts.apis.io/skuid/packages/skuid-packages.yml
  title: ''
  type: Packages
  url: packages/skuid-packages.yml
- group: build
  href: https://artifacts.apis.io/skuid/cli/skuid-cli.yml
  title: ''
  type: CLI
  url: cli/skuid-cli.yml
- group: design
  href: https://artifacts.apis.io/skuid/lifecycle/skuid-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skuid-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/skuid/security/skuid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skuid-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/skuid/llms/skuid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skuid-llms.txt
created: '2026-07-17'
description: Skuid is a low-code application-development platform for building custom, data-connected user experiences on top of Salesforce and other enterprise systems. Builders assemble Pages from configurable UI components bound to Models, which read and write data through Data Sources (Salesforce, REST, OData, SQL, Google, OpenAI, and more). Rather than a hosted REST API, Skuid exposes a client-side JavaScript API (skuid.model, skuid.$, snippets, and component-specific APIs) plus a data-source Merge API, and ships first-party developer tooling — a Go deployment CLI (skuid-cli) and a Salesforce DX plugin (skuid-sfdx) for moving metadata between environments. Skuid was acquired by Nintex and is now delivered as Nintex Apps. Originally surfaced as a portfolio company of ICONIQ Capital and enriched by the API Evangelist pipeline.
image: https://docs.skuid.com/latest/en/_static/img/logo-landing.svg
layout: provider
modified: '2026-07-21'
name: Skuid
nav: Providers
network: true
overview: 'Skuid is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise Software, Low-Code, No-Code, and Application Development.


  Skuid''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 12 more developer resources.'
random_paper: 24
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 27.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.39
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 55.4
    operational_transparency: 40.5
  previous_composite: 26.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/skuid/skuid-2026-09-02T155745.png
security:
- kind: domain-security
  name: Skuid Domain Security
  slug: skuid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: skuid
tags:
- Company
- Enterprise Software
- Low-Code
- No-Code
- Application Development
- Salesforce
- User Experience
- Data Integration
website: https://www.skuid.com/
---
