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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API to publish files and websites, manage projects, and retrieve stats. Provides endpoints for account info, project listing, creation, update, deletion, file management, and stats.
  name: droply API
  slug: droply-api
- baseURL: https://droply.so/api/v1
  baseurl_source: declared
  description: 'Put HTML pages, websites and files online as shareable links (name.droply.page), then manage them: update content, set passwords, connect custom domains and read stats. Included on the Plus plan and a'
  name: droply API API
  slug: droply-api-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/droply-so/plans/droply-so-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/droply-so-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/droply-so/rules/droply-so-rules.yml
  title: ''
  type: Spectral
  url: rules/droply-so-rules.yml
- group: design
  href: https://artifacts.apis.io/droply-so/json-ld/droply-so-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/droply-so-context.jsonld
- group: design
  href: https://artifacts.apis.io/droply-so/vocabulary/droply-so-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/droply-so-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/droply-so/data-model/droply-so-data-model.yml
  title: ''
  type: DataModel
  url: data-model/droply-so-data-model.yml
- group: auth
  href: https://artifacts.apis.io/droply-so/security/droply-so-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/droply-so-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/droply-so/errors/droply-so-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/droply-so-problem-types.yml
- group: design
  href: https://artifacts.apis.io/droply-so/conformance/droply-so-conformance.yml
  title: ''
  type: Conformance
  url: conformance/droply-so-conformance.yml
- group: agent
  href: https://artifacts.apis.io/droply-so/llms/droply-so-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/droply-so-llms.txt
- group: auth
  href: https://artifacts.apis.io/droply-so/well-known/droply-so-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/droply-so-security.txt
- group: auth
  href: https://artifacts.apis.io/droply-so/well-known/droply-so-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/droply-so-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/droply-so/well-known/droply-so-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/droply-so-well-known.yml
- group: other
  href: https://artifacts.apis.io/droply-so/hosts/droply-so-hosts.yml
  title: ''
  type: Hosts
  url: hosts/droply-so-hosts.yml
- group: other
  href: https://artifacts.apis.io/droply-so/vendors/droply-so-vendors.yml
  title: ''
  type: Vendors
  url: vendors/droply-so-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://droply.so/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.droply.so\
- group: auth
  href: https://artifacts.apis.io/droply-so/security/droply-so-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/droply-so-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/droply-so/security/droply-so-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/droply-so-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://droply.so
- group: docs
  title: ''
  type: Documentation
  url: https://docs.droply.so/
- group: commercial
  title: ''
  type: Pricing
  url: https://droply.so/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://droply.so/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://droply.so/privacy
- group: operate
  title: ''
  type: Support
  url: https://droply.so/help
- group: company
  title: ''
  type: Blog
  url: https://droply.so/blog
- group: start
  title: ''
  type: SignUp
  url: https://droply.so/auth
- group: start
  title: ''
  type: GettingStarted
  url: https://droply.so/start
created: '2026-12-12'
description: Droply provides an instant file-to-link and HTML hosting service that lets freelancers, creators, and AI builders turn any file or AI‑generated page into a shareable link. Users can upload files such as PDFs, images, ZIP archives, or HTML without needing an account, and the platform offers free and paid plans with features like password protection, expiration dates, and analytics. The service integrates with AI tools like Claude to generate pages directly, and includes templates for various use cases such as resumes, menus, and project proposals.
image: https://droply.so/opengraph-image?b0bd2b35ef1b1c60
json_schemas:
- name: DnsRecord
  property_count: 3
  slug: droply-so-dns-record
- name: Site
  property_count: 10
  slug: droply-so-site
jsonld:
- class_count: 3
  name: Droply So Context
  property_count: 13
  slug: droply-so-context
layout: provider
modified: '2026-12-12'
name: droply
nav: Providers
network: true
overview: 'droply publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Company, File Hosting, Link Sharing, AI Integration, and Freelancers.


  The droply catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  droply''s developer surface includes changelog, documentation, pricing, support, engineering blog, signup flow, getting-started guide, and 20 more developer resources.'
plans:
- name: droply Plans Pricing
  plan_count: 6
  slug: droply-so-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: droply API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: droply-so-rules
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 15.1
      score: 31.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.31
  coverage:
    artifact_dirs: 19
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 62.6
    developer_ergonomics: 37.2
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.3
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: droply Domain Security
  slug: droply-so-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: droply Vulnerability Disclosure
  slug: droply-so-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: droply-so
tags:
- Company
- File Hosting
- Link Sharing
- AI Integration
- Freelancers
website: https://droply.so
---
