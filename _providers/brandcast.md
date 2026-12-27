---
access_model:
  confidence: high
  label: Vendor-issued API key
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - https://developer.brandcast.io/
  - plans/brandcast-plans-pricing.yml
  - '{''url'': ''https://www.brandcast.com'', ''status'': 302, ''note'': ''declared website redirects to https://www.sites.design/ — a different registrable domain (brandcast.com -> sites.design), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 1
  name: Brandcast Agentic Access
  operation_count: 26
  slug: brandcast-agentic-access
  summary_line: 26 operations · 12 acting · 1 human-in-the-loop
api_count: 9
apis:
- baseURL: https://api.brandcast-prod.io
  baseurl_source: declared
  description: The Account API from Brandcast — 1 operation(s) for account.
  name: Brandcast Account API
  slug: brandcast-account-api
- baseURL: https://api.brandcast-prod.io
  baseurl_source: declared
  description: The Salesforce API from Brandcast — 1 operation(s) for salesforce.
  name: Brandcast Salesforce API
  slug: brandcast-salesforce-api
- baseURL: https://api.brandcast-prod.io
  baseurl_source: declared
  description: The Templates API from Brandcast — 4 operation(s) for templates.
  name: Brandcast Templates API
  slug: brandcast-templates-api
- baseURL: https://api.brandcast-prod.io
  baseurl_source: declared
  description: The Websites API from Brandcast — 13 operation(s) for websites.
  name: Brandcast Websites API
  slug: brandcast-websites-api
artifact_total: 21
collections:
- collection_type: open
  name: Brandcast Account API
  slug: open-brandcast-account
- collection_type: open
  name: Brandcast Salesforce API
  slug: open-brandcast-salesforce
- collection_type: open
  name: Brandcast Templates API
  slug: open-brandcast-templates
- collection_type: open
  name: Brandcast Websites API
  slug: open-brandcast-websites
common:
- group: other
  href: https://artifacts.apis.io/brandcast/capabilities/brandcast-capability-edges.yml
  title: Brandcast Business Capability Map
  type: CapabilityMap
  url: capabilities/brandcast-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/brandcast/overlays/brandcast-websites-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/brandcast-websites-overlay.yaml
- group: other
  href: https://artifacts.apis.io/brandcast/overlays/brandcast-templates-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/brandcast-templates-overlay.yaml
- group: other
  href: https://artifacts.apis.io/brandcast/overlays/brandcast-salesforce-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/brandcast-salesforce-overlay.yaml
- group: other
  href: https://artifacts.apis.io/brandcast/overlays/brandcast-account-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/brandcast-account-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/brandcast/agentic-access/brandcast-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/brandcast-agentic-access.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.brandcast.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.brandcast.io/
- group: auth
  href: https://artifacts.apis.io/brandcast/authentication/brandcast-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brandcast-authentication.yml
- group: auth
  href: https://artifacts.apis.io/brandcast/security/brandcast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brandcast-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/brandcast/llms/brandcast-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brandcast-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/brandcast
- group: company
  title: ''
  type: Website
  url: https://www.brandcast.com
- group: start
  title: ''
  type: GettingStarted
  url: https://tutorials.sites.design/
- group: operate
  title: ''
  type: Support
  url: https://support.timesites.com/en/
- group: start
  title: ''
  type: Login
  url: https://app.brandcast.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sites.design/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sites.design/privacy-policy/
- group: design
  href: https://artifacts.apis.io/brandcast/conventions/brandcast-conventions.yml
  title: ''
  type: Conventions
  url: conventions/brandcast-conventions.yml
- group: design
  href: https://artifacts.apis.io/brandcast/errors/brandcast-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/brandcast-problem-types.yml
- group: design
  href: https://artifacts.apis.io/brandcast/data-model/brandcast-data-model.yml
  title: ''
  type: DataModel
  url: data-model/brandcast-data-model.yml
- group: design
  href: https://artifacts.apis.io/brandcast/lifecycle/brandcast-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/brandcast-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/brandcast/changelog/brandcast-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/brandcast-changelog.yml
- group: design
  href: https://artifacts.apis.io/brandcast/conformance/brandcast-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brandcast-conformance.yml
- group: auth
  href: https://artifacts.apis.io/brandcast/security/brandcast-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/brandcast-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/brandcast/security/brandcast-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/brandcast-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/brandcast/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/brandcast/plans/brandcast-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brandcast-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/brandcast/rate-limits/brandcast-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/brandcast-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/brandcast/terms/brandcast-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brandcast-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brandcast/eligibility/brandcast-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brandcast-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/brandcast/data-license/brandcast-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brandcast-data-license.yml
created: '2026-07-17'
description: Brandcast is a no-code digital customer experience and website platform, founded in 2013 and backed by Shasta Ventures, that fuses web design, content creation, and brand asset management into a single system. Business and marketing teams use its Design Studio to build and maintain branded websites, sales proposals, brochures, and content programs, with Salesforce integration for personalized, trackable sites. The Brandcast API opens the Design Studio to developers to create websites from templates and update site content, authenticated with an API key sent in the x-api-key header over HTTPS. Brandcast's website product has since been rebranded as "Sites" and joined Vev; the developer API portal remains at developer.brandcast.io.
finops:
- has_sources: true
  method: derived
  name: Brandcast Finops
  primary_unit: ''
  service_category: ''
  slug: brandcast-finops
  template: true
image: https://brandcast-cdn.global.ssl.fastly.net/61c3bb24-acd1-4c34-a5e0-3af04a2afb9a/71efcf85-6914-4a7e-9e50-1667c8d865f7/3c7a4af9ee3e6c75f4a0153bd866a9d9/brandcast.png
layout: provider
modified: '2026-08-13'
name: Brandcast
nav: Providers
network: true
overview: 'Brandcast publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Salesforce API, Templates API, and 1 more. Tagged areas include Company, Enterprise Software, No-Code, Website Builder, and Content Management.


  The Brandcast catalog on APIs.io includes 1 Spectral governance ruleset.


  Brandcast''s developer surface includes documentation, authentication, getting-started guide, support, changelog, and 27 more developer resources.'
plans:
- name: Brandcast Plans Pricing
  plan_count: 0
  slug: brandcast-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Brandcast Rate Limits
  slug: brandcast-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Brandcast API Rules
  rule_count: 63
  severity_counts:
    error: 57
    hint: 0
    info: 3
    warn: 3
  slug: brandcast-rules
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 47.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.35
  coverage:
    artifact_dirs: 34
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 61.7
    developer_ergonomics: 55.2
    discoverability: 78.6
    operational_transparency: 28.6
  previous_composite: 51.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/brandcast/brandcast-2026-07-25T203717.png
security:
- kind: authentication
  name: Brandcast Authentication
  slug: brandcast-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Brandcast Domain Security
  slug: brandcast-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Brandcast Vulnerability Disclosure
  slug: brandcast-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Brandcast Trust Center
  slug: brandcast-trust-center
  summary_line: count, named, note
skill_count: 4
skills:
- name: brandcast-create-website-from-template
  slug: brandcast-create-website-from-template
  url: https://artifacts.apis.io/brandcast/skills/brandcast-create-website-from-template.md
- name: brandcast-publish-website
  slug: brandcast-publish-website
  url: https://artifacts.apis.io/brandcast/skills/brandcast-publish-website.md
- name: brandcast-salesforce-tracking
  slug: brandcast-salesforce-tracking
  url: https://artifacts.apis.io/brandcast/skills/brandcast-salesforce-tracking.md
- name: brandcast-update-website-content
  slug: brandcast-update-website-content
  url: https://artifacts.apis.io/brandcast/skills/brandcast-update-website-content.md
slug: brandcast
tags:
- Company
- Enterprise Software
- No-Code
- Website Builder
- Content Management
- Digital Experience
- Web Design
- Brand Management
website: https://www.brandcast.com
---
