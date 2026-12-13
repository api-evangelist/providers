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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.4
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 2
common:
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: agent
  href: https://artifacts.apis.io/vids/llms/vids-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vids-llms.txt
- group: agent
  href: https://artifacts.apis.io/vids/well-known/vids-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vids-well-known.yml
- group: other
  href: https://artifacts.apis.io/vids/hosts/vids-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vids-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://support.google.com/
- group: auth
  title: ''
  type: Security
  url: https://workspace.google.com/security/
- group: company
  title: ''
  type: Newsroom
  url: https://cloud.google.com/press/
- group: start
  title: ''
  type: Login
  url: https://photos.google.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.google.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.home.google.com/matter/checklist
- group: auth
  href: https://artifacts.apis.io/vids/security/vids-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vids-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vids/security/vids-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vids-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/googleworkspace
- group: company
  title: ''
  type: Website
  url: https://workspace.google.com/products/vids/
- group: docs
  title: ''
  type: Documentation
  url: https://support.google.com/vids
- group: commercial
  title: ''
  type: Pricing
  url: https://workspace.google.com/pricing.html
- group: start
  title: ''
  type: Signup
  url: https://workspace.google.com/products/vids/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.google.com/vids
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.google.com/a/users/answer/9282720
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policies.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://workspace.google.com/blog/
coverage:
  checked: '2026-11-11'
  detail: Google Vids ships no public API of its own -- no developers.google.com/workspace/vids reference (404), no vids.googleapis.com discovery document (404), and no vids entry in the Google API Discovery directory.
  evidence:
  - status: 404
    url: https://developers.google.com/workspace/vids
  - status: 404
    url: https://vids.googleapis.com/$discovery/rest?version=v1
  - status: 200
    url: https://workspace.google.com/products/vids/
  reason: no-developer-program
  state: none
created: '2026-05-11'
description: Google Vids is an AI-powered video creation and editing application in Google Workspace that enables business users to produce professional videos without design expertise by combining Gemini-assisted outlining, Veo 3 generative video clips, AI avatars, recording studio capabilities, and a royalty-free stock media library. Vids is available on Business and Enterprise Workspace plans as well as Google AI Pro and Ultra consumer plans, with collaboration handled through standard Workspace sharing controls. There is no public developer REST API for Google Vids at this time; this index tracks the product as a documentation-only reference.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vids.png
layout: provider
modified: '2026-11-11'
name: Google Vids
nav: Providers
network: true
overview: 'Google Vids is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Video Creation, AI Video, Google Workspace, Generative AI, and Collaboration.


  Google Vids'' developer surface includes sandbox, support, getting-started guide, documentation, pricing, signup flow, engineering blog, and 15 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.86
      facet: regulatory
      mean: 17.9
      score: 23.6
      weight: 0.15
    base: 20.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.08
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -1.1
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 22.2
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 23.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vids/vids-2026-06-20T201024.png
security:
- kind: domain-security
  name: Google Vids Domain Security
  slug: vids-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Vids Vulnerability Disclosure
  slug: vids-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vids
tags:
- Video Creation
- AI Video
- Google Workspace
- Generative AI
- Collaboration
- Productivity
- Video Editing
website: https://workspace.google.com/products/vids/
---
