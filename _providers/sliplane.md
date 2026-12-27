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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 23.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Sliplane Control API is a REST API at https://ctrl.sliplane.io/v0 for programmatically managing organizations, projects, services, deployments, custom domains, registry credentials, servers, volum
  name: Sliplane Control API
  slug: control-api
- description: 'The Sliplane MCP server exposes the Sliplane Control API as Model Context Protocol tools so AI assistants (Claude, Cursor, VS Code) can manage deployments, projects, services, and infrastructure on a '
  name: Sliplane MCP Server
  slug: mcp
artifact_total: 5
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/sliplane/mcp/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/sliplane/mcp/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/sliplane/security/sliplane-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sliplane-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sliplane/security/sliplane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sliplane-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sliplane.io
- group: commercial
  title: ''
  type: Pricing
  url: https://sliplane.io/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sliplane.io
- group: docs
  title: ''
  type: APIReference
  url: https://ctrl.sliplane.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sliplane.io/mcp/getting-started
- group: other
  title: ''
  type: Apps
  url: https://sliplane.io/apps
- group: build
  title: ''
  type: Tools
  url: https://sliplane.io/tools
- group: company
  title: ''
  type: Blog
  url: https://sliplane.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://sliplane.io/categories/changelog
- group: operate
  title: ''
  type: Status
  url: https://sliplane.instatus.com/
- group: company
  title: ''
  type: About
  url: https://sliplane.io/about
- group: company
  title: ''
  type: Careers
  url: https://sliplane.io/careers
- group: operate
  title: ''
  type: Contact
  url: https://sliplane.io/contact
- group: operate
  title: ''
  type: Support
  url: mailto:support@sliplane.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sliplane.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iubenda.com/privacy-policy/57501407
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.iubenda.com/privacy-policy/57501407/cookie-policy
- group: auth
  title: ''
  type: LegalDisclosure
  url: https://sliplane.io/legal
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://sliplane.io/legal/dpa
- group: other
  title: ''
  type: FairUsePolicy
  url: https://sliplane.io/fair-use
- group: other
  title: ''
  type: AbuseReport
  url: https://sliplane.io/abuse-report
- group: build
  title: ''
  type: GitHub
  url: https://github.com/sliplane
- group: commercial
  href: https://artifacts.apis.io/sliplane/terms/sliplane-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sliplane-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sliplane/privacy/sliplane-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sliplane-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sliplane/compliance/sliplane-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sliplane-compliance.yml
- group: other
  href: https://artifacts.apis.io/sliplane/eligibility/sliplane-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sliplane-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sliplane/ai-preferences/sliplane-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sliplane-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sliplane/data-license/sliplane-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sliplane-data-license.yml
created: '2026-05-25'
description: Sliplane is a Germany-based Container-as-a-Service (CaaS) platform that lets developers build, run, and monitor Dockerized applications in the cloud with simple, transparent, hourly server pricing and unlimited services per server. The platform positions itself as a European alternative to Heroku, Render, Fly.io, and Railway, offering push-to-deploy from GitHub, one-click deployment of 400k+ Docker Hub images, environment variable and secret management, free SSL certificates, custom domains, daily volume backups, private networking via Twingate, SSH access, health checks, log streaming, and service metrics. Servers are available in Germany, Finland, US East, US West, and Singapore, with five tier sizes ranging from a 2 vCPU / 2 GB Base server at roughly EUR 9/month to a 16 vCPU / 32 GB XX-Large server at roughly EUR 224/month. Sliplane exposes a public REST API at ctrl.sliplane.io/v0 covering identity, projects, services, deployments, domains, events, logs, metrics, pause/unpause,
  registry credentials, servers, volumes, and OAuth clients, with both API key (api_rw_/api_ro_) and OAuth authentication. Sliplane also operates a hosted Model Context Protocol (MCP) server at mcp.sliplane.io that mirrors the public API for AI-assistant-driven deployment management, alongside a Python MCP reference implementation, a Go SDK for the underlying DataPacket infrastructure, a reverse-proxy image, a Postgres-SSL image, an Open WebUI theme, and numerous Dockerized application boilerplates published under the sliplane GitHub organization.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sliplane.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.sliplane.io over HTTP.
  name: Sliplane MCP Server
  slug: sliplane
modified: '2026-05-25'
name: Sliplane
nav: Providers
network: true
overview: 'Sliplane is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Container Hosting, Docker Hosting, Container As A Service, Platform-as-a-Service, and Push To Deploy.


  Sliplane''s developer surface includes pricing, documentation, API reference, tooling, engineering blog, changelog, status page, and 25 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: base
      contribution: -2.82
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 28.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.38
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  open_source:
    applies: true
    score: 0.0
  previous_composite: 25.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sliplane/sliplane-2026-06-20T194030.png
security:
- kind: domain-security
  name: Sliplane Domain Security
  slug: sliplane-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Sliplane Trust Center
  slug: sliplane-trust-center
  summary_line: ISO 27001, GDPR
slug: sliplane
tags:
- Container Hosting
- Docker Hosting
- Container As A Service
- Platform-as-a-Service
- Push To Deploy
- Cloud Infrastructure
- European Cloud
- Germany
- Developer Tools
- DevOps
- MCP
website: https://sliplane.io
---
