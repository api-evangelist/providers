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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: documented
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.6
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: Cloud compilation and code-signing service for Android and iOS React Native apps. Submits build jobs via eas-cli or programmatic token access, returns build artifacts, and fires BUILD webhooks on comp
  name: EAS Build API
  slug: eas-build-api
- description: Automated upload service that publishes compiled app binaries to the Apple App Store and Google Play Store directly from the cloud. Fires SUBMIT webhooks on completion. Removes manual upload steps and
  name: EAS Submit API
  slug: eas-submit-api
- description: Over-the-air update delivery service that pushes JavaScript bundle fixes directly to end users without requiring a full app store submission. Tracks Monthly Active Users (MAU) and delivers updates via
  name: EAS Update API
  slug: eas-update-api
- description: CI/CD automation service for React Native apps supporting scheduled cron jobs, Slack integration, and automated build and release pipelines. Extends EAS Build and Submit with workflow orchestration. I
  name: EAS Workflows API
  slug: eas-workflows-api
- description: Edge deployment service for Expo Router and React Native web applications, including API routes. Provides 100,000 monthly requests, 1 million CPU-ms, and 1 GB storage on all plans, with global CDN del
  name: EAS Hosting API
  slug: eas-hosting-api
- description: Expo's hosted push notification broker that abstracts Apple APNs and Google FCM into a single REST endpoint. Delivers push messages to iOS and Android devices registered with the Expo Push Token syste
  name: Push Notifications API
  slug: push-notifications-api
- description: Event notification system that delivers HTTP POST payloads to configured endpoints when EAS Build or EAS Submit jobs complete. Payloads are signed with HMAC-SHA1 using a shared secret. Supports expone
  name: EAS Webhooks API
  slug: eas-webhooks-api
artifact_total: 15
common:
- group: auth
  href: https://artifacts.apis.io/expo/security/expo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/expo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/expo/security/expo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/expo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/expo/security/expo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/expo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://expo.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.expo.dev
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/expo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/expo-dev
- group: company
  title: ''
  type: Blog
  url: https://expo.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://expo.dev/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.expo.dev
- group: other
  title: ''
  type: X
  url: https://x.com/expo
- group: operate
  title: ''
  type: ChangeLog
  url: https://expo.dev/changelog
- group: build
  title: ''
  type: CLI
  url: https://github.com/expo/eas-cli
- group: commercial
  href: https://artifacts.apis.io/expo/plans/expo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/expo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/expo/rate-limits/expo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/expo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/expo/finops/expo-finops.yml
  title: ''
  type: FinOps
  url: finops/expo-finops.yml
- group: other
  href: https://artifacts.apis.io/expo/compliance/expo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/expo-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/expo/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/expo/tuft-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/expo/exact
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/expo/expo-agent-cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/expo/agent-templates
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/expo/expo-livekit-template
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/expo/code-review-cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/expo/expo-harbor-eval
created: 2026-06-13
description: Expo is a React Native development platform providing cloud infrastructure for building, submitting, updating, and managing mobile apps. Expo Application Services (EAS) delivers REST and CLI-driven APIs for EAS Build (cloud compilation and code signing for Android and iOS), EAS Submit (automated App Store and Google Play submissions), EAS Update (over-the-air JavaScript bundle delivery), EAS Workflows (CI/CD pipelines with cron and Slack integration), EAS Hosting (edge deployment of Expo Router and React Native web apps), EAS Insights (analytics), EAS Observe (performance monitoring), and a Push Notifications broker. All services are accessible programmatically via the eas-cli, Personal Access Tokens, or Robot User tokens, and support webhooks for build and submission events.
finops:
- has_sources: false
  method: generated
  name: Expo Finops
  primary_unit: ''
  service_category: ''
  slug: expo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/expo.png
jsonld:
- class_count: 11
  name: Expo Context
  property_count: 33
  slug: expo-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.expo.dev over HTTP.
  name: Expo MCP Server
  slug: expo
modified: '2026-06-13'
name: Expo
nav: Providers
network: true
overview: 'Expo is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include React Native, Mobile Development, Build Automation, Over-the-Air Updates, and CI/CD.


  The Expo catalog on APIs.io includes 1 JSON-LD context.


  Expo''s developer surface includes documentation, engineering blog, pricing, changelog, CLI, and 20 more developer resources.'
plans:
- name: Expo Plans Pricing
  plan_count: 4
  slug: expo-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Expo Rate Limits
  slug: expo-rate-limits
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    base: 30.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.56
  coverage:
    artifact_dirs: 12
    catalog_earned: 54.0
    catalog_earned_first_party: 0.0
    catalog_gap: 61.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 14.3
    developer_ergonomics: 38.8
    discoverability: 73.3
    operational_transparency: 50.0
  previous_composite: 32.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/expo/expo-2026-06-20T180939.png
security:
- kind: domain-security
  name: Expo Domain Security
  slug: expo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Expo Vulnerability Disclosure
  slug: expo-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Expo Trust Center
  slug: expo-trust-center
  summary_line: SOC 2, GDPR
slug: expo
tags:
- React Native
- Mobile Development
- Build Automation
- Over-the-Air Updates
- CI/CD
- App Store Submission
- Push Notifications
- Cloud Build
- Developer Tools
website: https://expo.dev
---
