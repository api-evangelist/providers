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
    cli: quarter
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.openfin.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://resources.here.io/docs/core/
- group: docs
  title: ''
  type: Documentation
  url: https://resources.here.io/docs/core/
- group: docs
  title: ''
  type: APIReference
  url: https://cdn.openfin.co/docs/javascript/stable/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://resources.here.io/docs/core/get-started/what-is-here-core
- group: operate
  title: ''
  type: Support
  url: https://www.here.io/support
- group: company
  title: ''
  type: Blog
  url: https://www.here.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openfin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.here.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.here.io/privacy
- group: build
  href: https://artifacts.apis.io/openfin/packages/openfin-packages.yml
  title: ''
  type: Packages
  url: packages/openfin-packages.yml
- group: build
  href: https://artifacts.apis.io/openfin/packages/openfin-packages.yml
  title: ''
  type: SDKs
  url: packages/openfin-packages.yml
- group: build
  href: https://artifacts.apis.io/openfin/cli/openfin-cli.yml
  title: ''
  type: CLI
  url: cli/openfin-cli.yml
- group: design
  href: https://artifacts.apis.io/openfin/components/openfin-components.yml
  title: ''
  type: Components
  url: components/openfin-components.yml
- group: design
  href: https://artifacts.apis.io/openfin/conformance/openfin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openfin-conformance.yml
- group: auth
  href: https://artifacts.apis.io/openfin/conformance/openfin-conformance.yml
  title: ''
  type: Compliance
  url: conformance/openfin-conformance.yml
- group: auth
  href: https://artifacts.apis.io/openfin/security/openfin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openfin-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/openfin/llms/openfin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openfin-llms.txt
- group: commercial
  href: https://artifacts.apis.io/openfin/terms/openfin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/openfin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/openfin/eligibility/openfin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/openfin-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/openfin/ai-preferences/openfin-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/openfin-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/openfin/data-license/openfin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/openfin-data-license.yml
created: '2026-07-17'
description: OpenFin — now branded HERE — is the operating-system layer for enterprise financial desktops. Its container/runtime lets web applications run as secure, interoperable desktop apps, adding Workspace surfaces (Home, Dock, Store, Notifications Center, Browser) and FDC3-based application interop. The developer surface is a JavaScript `fin` runtime/container API (with Java and .NET adapters and a rich set of @openfin npm packages), not a REST/HTTP API. OpenFin is deployed across banks and financial institutions and is backed by Bain Capital Ventures. This profile was enriched from OpenFin/HERE's public developer surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openfin.png
layout: provider
modified: '2026-07-20'
name: OpenFin
nav: Providers
network: true
overview: 'OpenFin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Financial Services, Desktop, and Containers.


  OpenFin''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, CLI, and 16 more developer resources.'
random_paper: 31
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 27.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.98
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 28.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/openfin/openfin-2026-08-07T190559.png
security:
- kind: domain-security
  name: OpenFin Domain Security
  slug: openfin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: openfin
tags:
- Company
- Fintech
- Financial Services
- Desktop
- Containers
- Interoperability
- FDC3
- Workspace
- Developer Tools
- Capital Markets
website: https://www.openfin.co/
---
