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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/uxpin/plans/uxpin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uxpin-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.uxpin.com/studio/feed/
- group: auth
  href: https://artifacts.apis.io/uxpin/security/uxpin-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/uxpin-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/uxpin/security/uxpin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uxpin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.uxpin.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.uxpin.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.uxpin.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.uxpin.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.uxpin.com/studio/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://updates.uxpin.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.uxpin.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.uxpin.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uxpin.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://www.uxpin.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.uxpin.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/UXPin
- group: operate
  title: ''
  type: Support
  url: mailto:support@uxpin.com
- group: auth
  title: ''
  type: Compliance
  url: https://www.uxpin.com/security
- group: agent
  href: https://artifacts.apis.io/uxpin/llms/uxpin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uxpin-llms.txt
- group: build
  href: https://artifacts.apis.io/uxpin/packages/uxpin-packages.yml
  title: ''
  type: Packages
  url: packages/uxpin-packages.yml
- group: build
  href: https://artifacts.apis.io/uxpin/packages/uxpin-packages.yml
  title: ''
  type: SDKs
  url: packages/uxpin-packages.yml
- group: build
  href: https://artifacts.apis.io/uxpin/cli/uxpin-cli.yml
  title: ''
  type: CLI
  url: cli/uxpin-cli.yml
- group: agent
  href: https://artifacts.apis.io/uxpin/well-known/uxpin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uxpin-well-known.yml
- group: design
  href: https://artifacts.apis.io/uxpin/conformance/uxpin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uxpin-conformance.yml
- group: design
  href: https://artifacts.apis.io/uxpin/lifecycle/uxpin-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/uxpin-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/uxpin/components/uxpin-components.yml
  title: ''
  type: Components
  url: components/uxpin-components.yml
- group: commercial
  href: https://artifacts.apis.io/uxpin/terms/uxpin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/uxpin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/uxpin/privacy/uxpin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/uxpin-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/uxpin/compliance/uxpin-compliance.yml
  title: ''
  type: Attestations
  url: compliance/uxpin-compliance.yml
- group: other
  href: https://artifacts.apis.io/uxpin/eligibility/uxpin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/uxpin-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/uxpin/ai-preferences/uxpin-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/uxpin-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/uxpin/data-license/uxpin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/uxpin-data-license.yml
created: '2026-07-17'
description: UXPin is an AI-powered, code-based design and prototyping platform where designers work with real production React components instead of vector approximations. Its Merge technology syncs a team's design system from Git or Storybook onto the design canvas, its Forge AI assistant generates and iterates UI constrained to that design system, and export is production-ready JSX referencing components already in the codebase. The developer surface is the open-source Merge toolchain - the @uxpin/merge-cli npm package that analyzes a component repository and pushes components to UXPin - rather than a public REST API.
finops:
- has_sources: true
  method: derived
  name: UXPin Finops
  primary_unit: seat
  service_category: ''
  slug: uxpin-finops
  template: false
image: https://cdn.buttercms.com/hEANM0hTqezomJsApfaQ
layout: provider
mcp_servers:
- description: Remote MCP server at api.uxpin.com over HTTP.
  name: UXPin MCP Server
  slug: uxpin
modified: '2026-10-06'
name: UXPin
nav: Providers
network: true
overview: 'UXPin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Design, Prototyping, Design Systems, and React.


  UXPin''s developer surface includes documentation, getting-started guide, pricing, engineering blog, changelog, signup flow, support, and 25 more developer resources.'
plans:
- name: UXPin Plans Pricing
  plan_count: 6
  slug: uxpin-plans-pricing
- name: UXPin Price Estimates
  plan_count: 0
  slug: uxpin-price-estimates
random_paper: 4
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 15.1
      score: 19.7
      weight: 0.15
    base: 41.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.5
  coverage:
    artifact_dirs: 26
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 58.3
    operational_transparency: 38.1
  previous_composite: 42.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/uxpin/uxpin-2026-09-02T165256.png
security:
- kind: domain-security
  name: UXPin Domain Security
  slug: uxpin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: UXPin Trust Center
  slug: uxpin-trust-center
  summary_line: SOC 2, PCI DSS, HIPAA, FedRAMP
slug: uxpin
tags:
- Company
- Design
- Prototyping
- Design Systems
- React
- Components
- Artificial Intelligence
- Developer Tools
website: https://www.uxpin.com/
---
