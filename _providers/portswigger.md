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
  band: human-only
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.8
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: The primary API for integrating with Burp Suite DAST, recommended for all new integrations. Exposes the broadest range of functionality including managing sites, initiating and monitoring scans, retri
  name: Burp Suite DAST GraphQL API
  slug: dast-graphql-api
- description: A REST API for Burp Suite DAST that offers compatibility for users familiar with the Burp Suite Professional API. Supports initiating scans from CI/CD systems and failing builds on issue detection. Th
  name: Burp Suite DAST REST API
  slug: dast-rest-api
- description: A local REST API built into Burp Suite Professional that allows external tools to interact with the running Burp Suite instance. Accessible at a configurable local service URL and API key combination.
  name: Burp Suite Professional REST API
  slug: professional-rest-api
- description: 'The Java-based extension API for building custom Burp Suite extensions (BApps). The Montoya API is the current standard for extension development, superseding the legacy Wiener API. Extensions can be '
  name: Burp Suite Montoya Extension API
  slug: montoya-extension-api
- description: An official Model Context Protocol (MCP) server extension for Burp Suite that bridges Burp Suite capabilities to AI clients such as Claude Desktop. Runs as an SSE server on localhost port 9876, exposi
  name: Burp Suite MCP Server
  slug: mcp-server
artifact_total: 12
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/PortSwigger/burp-extensions-montoya-api/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/PortSwigger/burp-extensions-montoya-api/releases
- group: auth
  href: https://artifacts.apis.io/portswigger/security/portswigger-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/portswigger-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/portswigger/security/portswigger-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/portswigger-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://portswigger.net
- group: docs
  title: ''
  type: Documentation
  url: https://portswigger.net/burp/documentation
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/portswigger
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/portswigger
- group: company
  title: ''
  type: Blog
  url: https://portswigger.net/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://portswigger.net/pricing
- group: other
  title: ''
  type: X
  url: https://twitter.com/PortSwigger
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://portswigger.net/burp/releases
- group: commercial
  href: https://artifacts.apis.io/portswigger/plans/portswigger-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/portswigger-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/portswigger/rate-limits/portswigger-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/portswigger-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/portswigger/finops/portswigger-finops.yml
  title: ''
  type: FinOps
  url: finops/portswigger-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/portswigger/agent-wrangler
created: '2026-06-12'
description: PortSwigger is the UK-based security research company behind Burp Suite, the industry-standard web and API security testing platform used by penetration testers and enterprise AppSec teams worldwide. The platform is available as Burp Suite Community Edition (free), Burp Suite Professional (manual testing toolkit), and Burp Suite DAST (enterprise dynamic application security testing). Developers can automate and integrate with Burp Suite DAST via a GraphQL API and a REST API, both secured with API key authentication. PortSwigger also provides the Montoya extension API for building custom Burp Suite extensions and an official MCP Server extension that bridges Burp Suite with AI clients such as Claude Desktop.
finops:
- has_sources: true
  method: generated
  name: PortSwigger Finops
  primary_unit: ''
  service_category: Security
  slug: portswigger-finops
  template: false
graphqls:
- description: PortSwigger exposes a native GraphQL API for Burp Suite DAST (Dynamic Application Security Testing). This is the recommended integration path for all new Burp Suite DAST integrations, providing the br
  name: PortSwigger GraphQL
  slug: portswigger-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/portswigger.png
jsonld:
- class_count: 39
  name: Portswigger Context
  property_count: 4
  slug: portswigger-context
layout: provider
modified: '2026-06-12'
name: PortSwigger
nav: Providers
network: true
overview: 'PortSwigger is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Web Security, Penetration Testing, DAST, and API Security.


  The PortSwigger catalog on APIs.io includes 1 JSON-LD context.


  PortSwigger''s developer surface includes documentation, engineering blog, pricing, release notes, and 12 more developer resources.'
plans:
- name: PortSwigger Plans Pricing
  plan_count: 3
  slug: portswigger-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 3
  name: PortSwigger Rate Limits
  slug: portswigger-rate-limits
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 15.1
      score: 13.7
      weight: 0.15
    base: 20.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.46
  coverage:
    artifact_dirs: 11
    catalog_earned: 49.0
    catalog_earned_first_party: 0.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 17.9
    discoverability: 62.5
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 20.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/portswigger/portswigger-2026-06-20T191938.png
security:
- kind: domain-security
  name: PortSwigger Domain Security
  slug: portswigger-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: PortSwigger Trust Center
  slug: portswigger-trust-center
  summary_line: ISO 27001, GDPR
slug: portswigger
tags:
- Security
- Web Security
- Penetration Testing
- DAST
- API Security
- Developer Tools
website: https://portswigger.net
---
